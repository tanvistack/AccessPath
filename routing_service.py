
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from dsa_engine.dijkstra import Dijkstra
from dsa_engine.cost_model import AccessibilityCostModel
from services.route_graph_builder import RouteGraphBuilder
from services.dsa_database_service import DSADatabaseService


class RoutingService:

    def __init__(self):

        self.database_service = DSADatabaseService()
        self.graph_builder = RouteGraphBuilder()

        self.cost_model = AccessibilityCostModel(
            stairs_penalty=300,
            ramp_bonus=10,
            uneven_surface_penalty=40,
            steep_path_penalty=40,
            blocked_penalty=1000
        )

    def find_route(self, source, destination, profile_name):

        locations = self.database_service.get_locations()
        segments = self.database_service.get_route_segments()
        profile_data = self.database_service.get_profile(profile_name)

        if not profile_data:
            return {
                "success": False,
                "message": "Accessibility profile not found."
            }

        location_map = {
            location["location_id"]: location["name"]
            for location in locations
        }

        name_to_id = {
            location["name"].strip().lower(): location["location_id"]
            for location in locations
        }

        source_id = name_to_id.get(source.strip().lower())
        destination_id = name_to_id.get(destination.strip().lower())

        if source_id is None or destination_id is None:
            return {
                "success": False,
                "message": "Source or destination location not found."
            }

        if source_id == destination_id:
            return {
                "success": False,
                "message": "Source and destination cannot be the same."
            }

        # Convert database segments into graph segments
        graph_segments = []

        for segment in segments:

            graph_segments.append({
                "start": segment["start_location_id"],
                "end": segment["end_location_id"],
                "distance": segment["distance"],
                "stairs": bool(segment["stairs"]),
                "ramp": bool(segment["ramp"]),
                "uneven_surface": bool(segment["uneven_surface"]),
                "steep": bool(segment["steep"]),
                "blocked": bool(segment["blocked"])
            })

        graph = self.graph_builder.build_graph(graph_segments)

        # Run Dijkstra using the custom Min Heap
        dijkstra = Dijkstra(graph, self.cost_model)

        profile = {
            "avoid_stairs": bool(profile_data["avoid_stairs"]),
            "prefer_ramps": bool(profile_data["prefer_ramps"]),
            "avoid_uneven_surface": bool(
                profile_data["avoid_uneven_surface"]
            ),
            "avoid_steep_paths": bool(
                profile_data["avoid_steep_paths"]
            )
        }

        result = dijkstra.find_shortest_path(
            source_id,
            destination_id,
            profile
        )

        if not result["path"]:

            return {
                "success": False,
                "message": "No suitable route was found."
            }

        path_names = [
            location_map[node]
            for node in result["path"]
        ]

        return {
            "success": True,
            "source": source,
            "destination": destination,
            "profile": profile_data["profile_name"],
            "path": path_names,
            "total_cost": round(result["distance"], 2),
            "segments": len(path_names) - 1,
            "message": "Accessible route calculated successfully."
        }


if __name__ == "__main__":

    service = RoutingService()

    result = service.find_route(
        "College",
        "Hospital",
        "wheelchair-Friendly"
    )

    print("\n===== ACCESSPATH ROUTING SERVICE =====")
    print(result)
    print("======================================")

