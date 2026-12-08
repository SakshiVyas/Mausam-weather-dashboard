"""Store favourite locations in a local JSON file."""

import json
import os


class FavouritesManager:
    def __init__(self):
        self.file_path = "data/favourites.json"

    def load_favourites(self):
        if not os.path.exists(self.file_path):
            return []

        with open(self.file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def write_favourites(self, cities):
        os.makedirs("data", exist_ok=True)
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(cities, file, indent=4)

    def same_location(self, first, second):
        return (first["latitude"] == second["latitude"]
                and first["longitude"] == second["longitude"])

    def save_favourite(self, city):
        cities = self.load_favourites()
        for saved in cities:
            if self.same_location(saved, city):
                return False

        cities.append({
            "name": city["name"],
            "country": city.get("country", ""),
            "latitude": city["latitude"],
            "longitude": city["longitude"],
        })
        self.write_favourites(cities)
        return True

    def remove_favourite(self, city):
        cities = self.load_favourites()
        for index, saved in enumerate(cities):
            if self.same_location(saved, city):
                cities.pop(index)
                self.write_favourites(cities)
                return True
        return False
