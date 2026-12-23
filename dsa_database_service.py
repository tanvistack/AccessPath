import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from database.db_manager import get_connection
class DSADatabaseService:
    """
    Loads database information required by the DSA engine.

    This service keeps database operations separate from
    Graph, Cost Model and Dijkstra.
    """
    
    def get_locations(self):
        """
        Get all locations from the database.

        Returns:
            List of dictionaries containing location information.
        """

        connection = get_connection()
        try:
            cursor = connection.execute(
                """
                SELECT
                    location_id,
                    name,
                    latitude,
                    longitude,
                    location_type
                FROM Locations
                ORDER BY location_id
                """
            )
            rows = cursor.fetchall()
            locations = []
            for row in rows:
                locations.append({
                    "location_id": row["location_id"],
                    "name": row["name"],
                    "latitude": row["latitude"],
                    "longitude": row["longitude"],
                    "location_type": row["location_type"]
                })
            return locations
        finally:
            connection.close()

    def get_accessibility_features(self):
        """
        Get accessibility features from the database.

        Returns:
            List of dictionaries containing feature information.
        """

        connection = get_connection()
        try:
            cursor = connection.execute(
                """
                SELECT
                    feature_id,
                    location_id,
                    feature_type,
                    status,
                    description
                FROM AccessibilityFeatures
                ORDER BY feature_id
                """
            )
            rows = cursor.fetchall()
            features = []
            for row in rows:
                features.append({
                    "feature_id": row["feature_id"],
                    "location_id": row["location_id"],
                    "feature_type": row["feature_type"],
                    "status": row["status"],
                    "description": row["description"]
                })
            return features
        finally:
            connection.close()

    def get_location_with_features(self, location_id):
        """
        Get one location and its accessibility features.

        Returns:
            Dictionary containing location information
            and its associated accessibility features.
        """
        connection = get_connection()
        try:
            location_cursor = connection.execute(
                """
                SELECT
                    location_id,
                    name,
                    latitude,
                    longitude,
                    location_type
                FROM Locations
                WHERE location_id = ?
                """,
                (location_id,)
            )
            location = location_cursor.fetchone()

            if location is None:
                return None
            feature_cursor = connection.execute(
                """
                SELECT
                    feature_id,
                    feature_type,
                    status,
                    description
                FROM AccessibilityFeatures
                WHERE location_id = ?
                ORDER BY feature_id
                """,
                (location_id,)
            )
            feature_rows = feature_cursor.fetchall()
            features = []
            for row in feature_rows:
                features.append({
                    "feature_id": row["feature_id"],
                    "feature_type": row["feature_type"],
                    "status": row["status"],
                    "description": row["description"]
                })

            return {
                "location_id": location["location_id"],
                "name": location["name"],
                "latitude": location["latitude"],
                "longitude": location["longitude"],
                "location_type": location["location_type"],
                "features": features
            }
        finally:
            connection.close()


    def get_route_segments(self):

        connection = get_connection()

        try:
            cursor = connection.execute("""
                SELECT
                    segment_id,
                    start_location_id,
                    end_location_id,
                    distance,
                    stairs,
                    ramp,
                    uneven_surface,
                    steep,
                    blocked
                FROM RouteSegments
                ORDER BY segment_id
            """)

            return [dict(row) for row in cursor.fetchall()]

        finally:
            connection.close()


    def get_profile(self, profile_name):

        connection = get_connection()

        try:
            cursor = connection.execute("""
                SELECT
                    profile_id,
                    profile_name,
                    avoid_stairs,
                    prefer_ramps,
                    avoid_uneven_surface,
                    avoid_steep_paths
                FROM AccessibilityProfiles
                WHERE LOWER(profile_name) = LOWER(?)
            """, (profile_name,))

            row = cursor.fetchone()

            return dict(row) if row else None

        finally:
            connection.close()


if __name__ == "__main__":
    service = DSADatabaseService()
    print("\n===== DATABASE → DSA TEST =====")
    print("\nLocations:")
    locations = service.get_locations()
    for location in locations:
        print(location)
    print("\nAccessibility Features:")
    features = service.get_accessibility_features()
    for feature in features:
        print(feature)
    print("\nCollege with features:")
    college = service.get_location_with_features(1)
    print(college)
    print("\n===============================\n")
