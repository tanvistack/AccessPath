import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from dsa_engine.graph import Graph
class RouteGraphBuilder:
    """
    Converts candidate route segment data into
    an AccessPath Graph.

    The routing service will eventually provide
    the candidate route segments.
    """

    def build_graph(self, segments):
        """
        Build a Graph from candidate route segments.

        Parameters:
            segments: List of dictionaries describing
                      connections between locations.

        Returns:
            Graph object.
        """

        graph = Graph()
        for segment in segments:
            graph.add_edge(
                start=segment["start"],
                end=segment["end"],
                distance=segment["distance"],
                stairs=segment.get("stairs", False),
                ramp=segment.get("ramp", False),
                uneven_surface=segment.get(
                    "uneven_surface",
                    False
                ),
                steep=segment.get("steep", False),
                blocked=segment.get("blocked", False)
            )
        return graph

if __name__ == "__main__":
    candidate_segments = [
        {
            "start": "College",
            "end": "Library",
            "distance": 500,
            "stairs": True,
            "ramp": False,
            "uneven_surface": False,
            "steep": False,
            "blocked": False
        },
        {
            "start": "Library",
            "end": "Hospital",
            "distance": 800,
            "stairs": False,
            "ramp": True,
            "uneven_surface": False,
            "steep": False,
            "blocked": False
        },
        {
            "start": "College",
            "end": "Hospital",
            "distance": 1500,
            "stairs": False,
            "ramp": True,
            "uneven_surface": False,
            "steep": False,
            "blocked": False
        }
    ]
    builder = RouteGraphBuilder()
    graph = builder.build_graph(candidate_segments)
    print("\n===== ROUTE → GRAPH TEST =====")
    graph.display()
    print("==============================\n")
