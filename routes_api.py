
from flask import Blueprint, request, jsonify

from services.geocoding_service import GeocodingService
from services.real_route_service import RealRouteService
from services.accessibility_data_service import AccessibilityDataService
from services.route_comparison import RouteComparison


routes_api = Blueprint("routes_api", __name__)

geocoder = GeocodingService()
router = RealRouteService()
accessibility_service = AccessibilityDataService()
comparison = RouteComparison()


@routes_api.route("/api/route", methods=["POST"])
def calculate_route():

    data = request.get_json(silent=True) or {}

    source = data.get("source", "").strip()
    destination = data.get("destination", "").strip()
    profile = data.get("profile", "").strip()

    if not source or not destination or not profile:

        return jsonify({
            "success": False,
            "message": "Please provide source, destination and profile."
        }), 400

    try:

        # STEP 1: Find real source location
        source_result = geocoder.search_places(source)

        if not source_result["success"] or not source_result["places"]:

            return jsonify({
                "success": False,
                "message": "Starting location could not be found."
            }), 404

        # STEP 2: Find real destination
        destination_result = geocoder.search_places(destination)

        if not destination_result["success"] or not destination_result["places"]:

            return jsonify({
                "success": False,
                "message": "Destination could not be found."
            }), 404

        # Initial integration uses the first geocoding match.
        # A location selection interface will be added later.

        source_place = source_result["places"][0]
        destination_place = destination_result["places"][0]

        source_coordinates = [
            source_place["longitude"],
            source_place["latitude"]
        ]

        destination_coordinates = [
            destination_place["longitude"],
            destination_place["latitude"]
        ]

        # STEP 3: Retrieve real pedestrian routes
        route_result = router.get_routes(
            source_coordinates,
            destination_coordinates,
            "foot-walking"
        )

        if not route_result["success"]:

            return jsonify({
                "success": False,
                "message": route_result["message"]
            }), 502

        # STEP 4: Calculate accessibility cost
        scored_routes = []

        for route in route_result["routes"]:

            score = accessibility_service.calculate_route_accessibility(
                route,
                profile
            )

            if score["success"]:

                # Preserve real route geometry for the map
                score["geometry"] = route["geometry"]

                score["distance_m"] = route["distance_m"]

                score["duration_seconds"] = route["duration_seconds"]

                score["segments"] = route.get("segments", [])

                scored_routes.append(score)

        if not scored_routes:

            return jsonify({
                "success": False,
                "message": "No routes could be evaluated."
            }), 422

        # STEP 5: Compare and rank routes
        comparison_result = comparison.compare_routes(
            scored_routes
        )

        if not comparison_result["success"]:

            return jsonify(comparison_result), 422

        # STEP 6: Send everything to the browser
        return jsonify({

            "success": True,

            "source": source_place["label"],

            "destination": destination_place["label"],

            "profile": profile,

            "source_coordinates": source_coordinates,

            "destination_coordinates": destination_coordinates,

            "recommended_route": comparison_result["recommended_route"],

            "routes": comparison_result["routes"],

            "total_routes": comparison_result["total_routes"],

            "message": "Accessible routes calculated successfully."

        }), 200

    except Exception as error:

        print("ROUTE API ERROR:", error)

        return jsonify({
            "success": False,
            "message": "An error occurred while calculating routes.",
            "error": str(error)
        }), 500

