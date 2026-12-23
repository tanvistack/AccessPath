
class AccessibilityDataService:

    SURFACE_NAMES = {
        0: "Unknown",
        1: "Paved",
        2: "Unpaved",
        3: "Asphalt",
        4: "Concrete",
        6: "Metal",
        7: "Wood",
        8: "Compacted Gravel",
        10: "Gravel",
        11: "Dirt",
        12: "Ground",
        13: "Ice or Snow",
        14: "Paving Stones",
        15: "Sand",
        17: "Grass",
        18: "Grass Paver"
    }

    STEEPNESS_NAMES = {
        -5: "Very steep downhill",
        -4: "Steep downhill",
        -3: "Moderate downhill",
        -2: "Downhill",
        -1: "Slight downhill",
        0: "Flat",
        1: "Slight incline",
        2: "Moderate incline",
        3: "Steep incline",
        4: "Very steep incline",
        5: "Extremely steep incline"
    }

    # Configurable project scoring weights.
    # These are initial design assumptions, not measured standards.

    SURFACE_PENALTIES = {
        0: 20,   # Unknown
        1: 0,    # Paved
        2: 40,   # Unpaved
        3: 0,    # Asphalt
        4: 0,    # Concrete
        6: 25,   # Metal
        7: 25,   # Wood
        8: 25,   # Compacted gravel
        10: 35,  # Gravel
        11: 40,  # Dirt
        12: 40,  # Ground
        13: 100, # Ice or snow
        14: 15,  # Paving stones
        15: 50,  # Sand
        17: 40,  # Grass
        18: 30   # Grass paver
    }

    PROFILE_WEIGHTS = {

        "wheelchair-friendly": {
            "surface": 1.8,
            "steepness": 2.0,
            "suitability": 1.0
        },

        "temporary-injury": {
            "surface": 1.2,
            "steepness": 1.6,
            "suitability": 1.0
        },

        "low-vision": {
            "surface": 1.0,
            "steepness": 1.0,
            "suitability": 1.0
        },

        "visual-impairment": {
            "surface": 1.0,
            "steepness": 1.0,
            "suitability": 1.0
        }
    }


    STEEPNESS_PENALTIES = {
        -5: 120,
        -4: 90,
        -3: 60,
        -2: 35,
        -1: 15,
        0: 0,
        1: 15,
        2: 35,
        3: 60,
        4: 90,
        5: 120
    }

    def get_summary(self, extras, feature_name):

        # ORS documentation uses "waytypes" in its
        # response in some versions.

        possible_names = [feature_name]

        if feature_name == "waytype":
            possible_names.append("waytypes")

        for name in possible_names:

            feature = extras.get(name, {})

            if isinstance(feature, dict):
                return feature.get("summary", [])

        return []

    def calculate_route_accessibility(self, route, profile="temporary-injury"):

        extras = route.get("extras", {})

        # Normalize selected profile
        profile = profile.strip().lower()

        weights = self.PROFILE_WEIGHTS.get(profile)

        if weights is None:
            return {
                "success": False,
                "message": "Unsupported accessibility profile."
            }

        surface_summary = self.get_summary(extras, "surface")
        steepness_summary = self.get_summary(extras, "steepness")
        suitability_summary = self.get_summary(extras, "suitability")
        waytype_summary = self.get_summary(extras, "waytype")

        total_distance = route.get("distance_m", 0)

        if total_distance <= 0:
            return {
                "success": False,
                "message": "Route distance is unavailable."
            }

        surface_penalty = 0
        steepness_penalty = 0

        known_surface_distance = 0
        unknown_surface_distance = 0

        # Calculate surface penalty
        for item in surface_summary:

            value = int(item["value"])
            distance = item.get("distance", 0)

            base_penalty = self.SURFACE_PENALTIES.get(value, 20)

            surface_penalty += (
                distance * base_penalty / 1000
            )

            if value == 0:
                unknown_surface_distance += distance
            else:
                known_surface_distance += distance

        # Calculate steepness penalty
        for item in steepness_summary:

            value = int(item["value"])
            distance = item.get("distance", 0)

            base_penalty = self.STEEPNESS_PENALTIES.get(value, 0)

            steepness_penalty += (
                distance * base_penalty / 1000
            )

        # Calculate average route suitability
        suitability_distance = 0
        suitability_total = 0

        for item in suitability_summary:

            value = float(item["value"])
            distance = item.get("distance", 0)

            suitability_total += value * distance
            suitability_distance += distance

        if suitability_distance > 0:

            average_suitability = (
                suitability_total / suitability_distance
            )

        else:
            average_suitability = None

        suitability_penalty = 0

        if average_suitability is not None:

            suitability_penalty = (
                (10 - average_suitability)
                * total_distance / 1000
                * 10
            )

        # Apply selected profile weights
        weighted_surface = surface_penalty * weights["surface"]

        weighted_steepness = (
            steepness_penalty * weights["steepness"]
        )

        weighted_suitability = (
            suitability_penalty * weights["suitability"]
        )

        total_penalty = (
            weighted_surface
            + weighted_steepness
            + weighted_suitability
        )

        total_cost = total_distance + total_penalty

        limitations = []

        if profile in ("low-vision", "visual-impairment"):
            limitations.append(
                "Lighting, tactile paving and crossing signals "
                "are not yet evaluated."
            )

        return {

            "success": True,

            "route_id": route.get("route_id"),

            "profile": profile,

            "distance_km": route.get("distance_km"),

            "duration_minutes": route.get("duration_minutes"),

            "surface_penalty": round(weighted_surface, 2),

            "steepness_penalty": round(weighted_steepness, 2),

            "suitability_penalty": round(weighted_suitability, 2),

            "average_suitability": (
                round(average_suitability, 2)
                if average_suitability is not None
                else None
            ),

            "known_surface_distance": round(
                known_surface_distance, 2
            ),

            "unknown_surface_distance": round(
                unknown_surface_distance, 2
            ),

            "total_cost": round(total_cost, 2),

            "limitations": limitations,

            "accessibility_data": {
                "surface": surface_summary,
                "steepness": steepness_summary,
                "waytypes": waytype_summary
            }

        }


