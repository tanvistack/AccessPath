
class RouteComparison:

    def compare_routes(self, routes):

        if not routes:
            return {
                "success": False,
                "message": "No routes available.",
                "routes": [],
                "total_routes": 0
            }

        # Keep only successfully evaluated routes
        valid_routes = [
            route.copy()
            for route in routes
            if route.get("success")
            and route.get("total_cost") is not None
        ]

        if not valid_routes:
            return {
                "success": False,
                "message": "No suitable routes available.",
                "routes": [],
                "total_routes": 0
            }

        # Sort by accessibility cost
        sorted_routes = sorted(
            valid_routes,
            key=lambda route: route["total_cost"]
        )

        # Assign ranking and recommendation status
        for index, route in enumerate(sorted_routes):

            route["rank"] = index + 1

            route["recommended"] = (index == 0)

        return {
            "success": True,

            "recommended_route": sorted_routes[0],

            "routes": sorted_routes,

            "total_routes": len(sorted_routes),

            "message": "Routes successfully ranked by accessibility cost."
        }

