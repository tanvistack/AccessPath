from dsa_engine.cost_model import AccessibilityCostModel
def test_normal_path():
    model = AccessibilityCostModel()
    path = [
        {
            "stairs": False,
            "ramp": False,
            "uneven_surface": False,
            "steep": False,
            "blocked": False
        }
    ]
    cost = model.calculate_cost(path)
    assert cost == 0
def test_stairs_penalty():
    model = AccessibilityCostModel()
    path = [
        {
            "stairs": True,
            "ramp": False,
            "uneven_surface": False,
            "steep": False,
            "blocked": False
        }
    ]
    cost = model.calculate_cost(path)
    assert cost == 100
def test_ramp_bonus():
    model = AccessibilityCostModel()
    path = [
        {
            "stairs": False,
            "ramp": True,
            "uneven_surface": False,
            "steep": False,
            "blocked": False
        }
    ]
    cost = model.calculate_cost(path)
    assert cost == 0
def test_uneven_surface_penalty():
    model = AccessibilityCostModel()
    path = [
        {
            "stairs": False,
            "ramp": False,
            "uneven_surface": True,
            "steep": False,
            "blocked": False
        }
    ]
    cost = model.calculate_cost(path)
    assert cost == 40

def test_steep_path_penalty():
    model = AccessibilityCostModel()
    path = [
        {
            "stairs": False,
            "ramp": False,
            "uneven_surface": False,
            "steep": True,
            "blocked": False
        }
    ]
    cost = model.calculate_cost(path)
    assert cost == 40


def test_blocked_path_penalty():
    model = AccessibilityCostModel()

    path = [
        {
            "stairs": False,
            "ramp": False,
            "uneven_surface": False,
            "steep": False,
            "blocked": True
        }
    ]

    cost = model.calculate_cost(path)
    assert cost == 1000
