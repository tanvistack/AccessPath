class AccessibilityCostModel:
    def __init__(
            self,
            stairs_penalty=100,
            ramp_bonus=10,
            uneven_surface_penalty=40,
            steep_path_penalty=40,
            blocked_penalty=1000
    ):
        self.stairs_penalty=stairs_penalty
        self.ramp_bonus=ramp_bonus
        self.uneven_surface_penalty=uneven_surface_penalty
        self.steep_path_penalty=steep_path_penalty
        self.blocked_penalty=blocked_penalty

    def calculate_cost(self,edge,profile):
        cost=edge["distance"]
        if edge["stairs"] and profile["avoid_stairs"]:
            cost+= self.stairs_penalty
        if edge["ramp"] and profile["prefer_ramps"]:
            cost-=self.ramp_bonus
        if(
            edge["uneven_surface"] and profile["avoid_uneven_surface"]
        ):
            cost+=self.uneven_surface_penalty
        if edge["steep"] and profile["avoid_steep_paths"]:
            cost+=self.steep_path_penalty
        if edge["blocked"]:
            cost+=self.blocked_penalty
        return max(cost,0)

if __name__ == "__main__":
    cost_model=AccessibilityCostModel()
    edge={
        "node":"Hospital",
        "distance":500,
        "stairs":True,
        "ramp":False,
        "uneven_surface":False,
        "steep":False,
        "blocked":False
    }
    wheelchair_profile={
        "avoid_stairs":True,
        "prefer_ramps":True,
        "avoid_uneven_surface":True,
        "avoid_steep_paths":True
    }
    cost=cost_model.calculate_cost(
        edge,
        wheelchair_profile
    )
    print("Accessbility-Aware cost:",cost)
