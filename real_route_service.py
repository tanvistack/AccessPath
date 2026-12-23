
import os
import requests

from dotenv import load_dotenv

load_dotenv()


class RealRouteService:

    def __init__(self):

        self.api_key = os.getenv("ORS_API_KEY")

        self.base_url = (
            "https://api.heigit.org/openrouteservice/v2/directions"
        )

        if not self.api_key:
            raise ValueError("ORS API key not found in .env")

    def get_routes(self, source, destination, profile="foot-walking"):

        """
        source and destination format:
        [longitude, latitude]
        """

        endpoint = f"{self.base_url}/{profile}/geojson"

        headers = {
            "Authorization": self.api_key,
            "Content-Type": "application/json"
        }

        payload = {
            "coordinates": [
                source,
                destination
            ],
            "preference": "recommended",
            "instructions": True,
            "extra_info": [
                "steepness",
                "surface",
                "suitability",
                "waytype"
            ]
        }

        try:

            response = requests.post(
                endpoint,
                json=payload,
                headers=headers,
                timeout=90
            )

            if not response.ok:
                return {
                    "success": False,
                    "message": response.text,
                    "routes": []
                }

            data = response.json()

            features = data.get("features", [])

            routes = []

            for index, feature in enumerate(features):

                properties = feature.get("properties", {})
                summary = properties.get("summary", {})

                geometry = feature.get("geometry", {})

                routes.append({

                    "route_id": index + 1,

                    "distance_m": summary.get("distance", 0),

                    "distance_km": round(
                        summary.get("distance", 0) / 1000, 2
                    ),

                    "duration_seconds": summary.get("duration", 0),

                    "duration_minutes": round(
                        summary.get("duration", 0) / 60, 1
                    ),

                    "geometry": geometry,

                    "segments": properties.get("segments", []),
                    "extras": properties.get("extras", {})

                })

            return {
                "success": True,
                "count": len(routes),
                "routes": routes,
                "message": "Candidate routes retrieved successfully."
            }

        except requests.exceptions.Timeout:

            return {
                "success": False,
                "message": "The routing service took too long to respond.",
                "routes": []
            }

        except requests.exceptions.RequestException as error:

            return {
                "success": False,
                "message": str(error),
                "routes": []
            }

        except ValueError:

            return {
                "success": False,
                "message": "Invalid response received from routing service.",
                "routes": []
            }


if __name__ == "__main__":

    service = RealRouteService()

    # Replace these with coordinates returned by your
    # GeocodingService. Order is longitude, latitude.

    source = [78.0, 30.0]
    destination = [78.0, 30.1]

    result = service.get_routes(
        source,
        destination,
        "foot-walking"
    )

    print("\n===== ACCESSPATH REAL ROUTES =====")

    if result["success"]:

        print("Routes found:", result["count"])

        for route in result["routes"]:

            print("\nRoute:", route["route_id"])
            print("Distance:", route["distance_km"], "km")
            print("Duration:", route["duration_minutes"], "minutes")

    else:

        print("Error:", result["message"])

    print("=================================")

