class Graph:
    def __init__(self):
        self.adjacency_list={}
    def add_node(self,node):
        if node not in self.adjacency_list:
            self.adjacency_list[node]=[]
    def add_edge(
        self,
        start,
        end,
        distance,
        stairs=False,
        ramp=False,
        uneven_surface=False,
        steep=False,
        blocked=False
    ):
        self.add_node(start)
        self.add_node(end)
        edge={
            "node":end,
            "distance":distance,
            "stairs":stairs,
            "ramp":ramp,
            "uneven_surface":uneven_surface,
            "steep":steep,
            "blocked":blocked
        }
        reverse_edge={
            "node":start,
            "distance":distance,
            "stairs":stairs,
            "ramp":ramp,
            "uneven_surface":uneven_surface,
            "steep":steep,
            "blocked":blocked   
        }
        self.adjacency_list[start].append(edge)
        self.adjacency_list[end].append(reverse_edge)
    def get_neighbors(self,node):
        return self.adjacency_list.get(node,[])
    def get_nodes(self):
        return list(self.adjacency_list.keys())
    def display(self):
        for node,edges in self.adjacency_list.items():
            print(f"{node}:")
            for edge in edges:
                print(
                    f" -> {edge['node']} | " 
                    f"distance={edge['distance']} | "
                    f"stairs={edge['stairs']} | "
                    f"ramp={edge['ramp']} | "
                    f"uneven={edge['uneven_surface']}|"
                    f"steep={edge['steep']} | "
                    f"blocked={edge['blocked']} |"
                    )

if __name__ =="__main__":
    graph=Graph()
    graph.add_edge(
        "College",
        "Library",
        500,
        stairs=True,
        ramp=False
    )
    graph.add_edge(
        "College",
        "Hospital",
        1500,
        stairs=False,
        ramp=True
    )
    graph.add_edge(
        "Library",
        "Hospital",
        800,
        stairs=False,
        ramp=True
    )
    graph.display()
