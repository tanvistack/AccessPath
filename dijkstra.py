from .min_heap import MinHeap
class Dijkstra:
    def __init__(self,graph,cost_model):
        self.graph=graph
        self.cost_model=cost_model
    def find_shortest_path(self,source,destination,profile):
        nodes = self.graph.get_nodes()

        if source not in nodes or destination not in nodes:
            return {
                "path": [],
                "distance": float("inf")
    }
        distances={}
        
        for node in self.graph.get_nodes():
            distances[node]=float("inf")
        distances[source]=0

        previous={}
        for node in self.graph.get_nodes():
            previous[node]=None

        processed=set()

        min_heap=MinHeap()
        min_heap.insert(0,source)

        while not min_heap.is_empty():
            current_distance,current_node=min_heap.extract_min()
            if current_distance != distances[current_node]:
                continue
            if current_node in processed:
                continue
            processed.add(current_node)
            if current_node==destination:
                break
            for edge in self.graph.get_neighbors(current_node):
                neighbor=edge["node"]
                edge_cost=self.cost_model.calculate_cost(
                    edge,
                    profile
                )
                new_distance=current_distance + edge_cost
                if new_distance<distances[neighbor]:
                    distances[neighbor]=new_distance
                    previous[neighbor]=current_node
                    min_heap.insert(
                        new_distance,
                        neighbor
                    )
        if distances[destination]==float("inf"):
            return{
            "path":[],
            "distance":float("inf")
            }
        path=[]
        current=destination
        while current is not None:
            path.append(current)
            current=previous[current]
        path.reverse()
        return{
            "path":path,
            "distance":distances[destination]
        }

#Testing
if __name__=="__main__":
    from graph import Graph
    from cost_model import AccessibilityCostModel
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
        1500,
        stairs=False,
        ramp=True
    )
    profile={
        "avoid_stairs":True,
        "prefer_ramps":True,
        "avoid_uneven_surface":True,
        "avoid_steep_paths":True
    }
    cost_model=AccessibilityCostModel(
        stairs_penalty=300,
        ramp_bonus=10,
        uneven_surface_penalty=40,
        steep_path_penalty=40,
        blocked_penalty=1000
    )
    dijkstra=Dijkstra(
        graph,
        cost_model
    )
    result=dijkstra.find_shortest_path(
        "College",
        "Hospital",
        profile
    )
    print("\n===AccessPath Dijkstra Test====")
    print("Source:","College")
    print("Destination:","Hospital")
    print("Path:",result["path"])
    print("Total Cost:",result["distance"])
    print("========================\n")
