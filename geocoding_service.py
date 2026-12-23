
import os
import requests
from dotenv import load_dotenv

load_dotenv()

class GeocodingService:

    def __init__(self):

        self.api_key = os.getenv("ORS_API_KEY")

        self.base_url = "https://api.heigit.org/pelias/v1/search"

        if not self.api_key:
            raise ValueError("OpenRouteService API key not found.")

    def search_places(self, place_name):

        headers = {
            "Authorization": self.api_key
        }

        params = {
            "text": place_name,
            "size": 5,
            "boundary.country": "IND"
        }

        try:

            response = requests.get(
                self.base_url,
                headers=headers,
                params=params,
                timeout=20
            )

            response.raise_for_status()

            data = response.json()

            places = []

            for feature in data.get("features", []):

                coordinates = feature["geometry"]["coordinates"]

                properties = feature.get("properties", {})

                places.append({
                    "name": properties.get("name", "Unknown"),
                    "label": properties.get("label", "Unknown location"),
                    "longitude": coordinates[0],
                    "latitude": coordinates[1]
                })

            return {
                "success": True,
                "places": places
            }

        except requests.exceptions.RequestException as error:

            return {
                "success": False,
                "message": str(error),
                "places": []
            }


if __name__ == "__main__":

    service = GeocodingService()

    result = service.search_places(
        "Graphic Era University, Dehradun"
    )

    print("\n===== ACCESSPATH LOCATION SEARCH =====")

    if result["success"]:

        for index, place in enumerate(result["places"], start=1):

            print(f"\nResult {index}")
            print("Name:", place["name"])
            print("Address:", place["label"])
            print("Latitude:", place["latitude"])
            print("Longitude:", place["longitude"])

    else:

        print("Error:", result["message"])

    print("\n======================================")

