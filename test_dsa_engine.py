import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from dsa_engine.graph import Graph
from dsa_engine.cost_model import AccessibilityCostModel
from dsa_engine.dijkstra import Dijkstra
def create_profile():
    return {
        "avoid_stairs":True,
        "prefer_ramps":True,
        "avoid_uneven_surface":True,
        "avoid_steep_paths":True
    }
def test_normal_route():
    print("\nTEST 1:Normal Route")
    graph=Graph()
    graph.add_edge(
        "College",
        "Library",
        500,
        stairs=False,
        ramp=True
    )
    graph.add_edge(
            "Library",
            "Hospital",
            500,
            stairs=False,
            ramp=True
        )
    graph.add_edge(
            "College",
            "Hospital",
            1500,
            stairs=False,
            ramp=True
        )
    cost_model=AccessibilityCostModel()
    dijkstra=Dijkstra(graph,cost_model)
    result=dijkstra.find_shortest_path(
        "College",
        "Hospital",
        create_profile()
    )
    print("Path:",result["path"])
    print("Cost:",result["distance"])
    assert result["path"]==[
        "College",
        "Library",
        "Hospital"
    ]
    print("PASS")

def test_accessibility_penalty():
    print("\nTEST 2:Accessbility Penalty")
    graph=Graph()
    graph.add_edge(
        "College",
        "Library",
        500,
        stairs=True,
        ramp=False
)
    graph.add_edge(
        "Library",
        "Hospital",
        800,
        stairs=False,
        ramp=True
    )
    graph.add_edge(
        "College",
        "Hospital",
        700,
        stairs=False,
        ramp=True
    )
    cost_model=AccessibilityCostModel(
        stairs_penalty=300,
        ramp_bonus=10
    )
    dijkstra=Dijkstra(graph,cost_model)
    result=dijkstra.find_shortest_path(
        "College",
        "Hospital",
        create_profile()
    )
    print("Path:",result["path"])
    print("Cost:",result["distance"])
    assert result["path"]==[
        "College",
        "Hospital"
    ]
    print("PASS")

def test_blocked_route():
    print("\nTEST 3: Blocked Route")
    graph = Graph()
    graph.add_edge(
        "College",
        "Hospital",
        700,
        ramp=True,
        blocked=True
    )
    graph.add_edge(
        "College",
        "Library",
        500,
        ramp=True
    )
    graph.add_edge(
        "Library",
        "Hospital",
        800,
        ramp=True
    )
    cost_model = AccessibilityCostModel(
        blocked_penalty=1000
    )
    dijkstra = Dijkstra(graph, cost_model)
    result = dijkstra.find_shortest_path(
        "College",
        "Hospital",
        create_profile()
    )
    print("Path:", result["path"])
    print("Cost:", result["distance"])
    assert result["path"] == [
        "College",
        "Library",
        "Hospital"
    ]
    print("PASS")  

def test_no_path():
    print("\nTEST 4: No Available Path")
    graph = Graph()
    graph.add_edge(
        "College",
        "Library",
        500
    )
    graph.add_node("Hospital")
    cost_model = AccessibilityCostModel()
    dijkstra = Dijkstra(graph, cost_model)
    result = dijkstra.find_shortest_path(
        "College",
        "Hospital",
        create_profile()
    )
    print("Path:", result["path"])
    print("Cost:", result["distance"])
    assert result["path"] == []
    print("PASS")

def main():
    print("\n================================")
    print("   ACCESSPATH DSA ENGINE TEST")
    print("================================")
    test_normal_route()
    test_accessibility_penalty()
    test_blocked_route()
    test_no_path()
    print("\n================================")
    print("ALL TESTS PASSED")
    print("================================")
if __name__ == "__main__":
    main()
