"""Get city and weather data from Open-Meteo"""

import json
from urllib.parse import urlencode
from urllib.request import urlopen


class WeatherAPI:
    def fetch_data(self, url):
        try:
            with urlopen(url, timeout=10) as response:
                return json.load(response)
        except (OSError, ValueError):
            return None

    def get_city_coordinates(self, city_name):
        parameters = {
            "name": city_name,
            "count": 5,
            "format": "json"
        }

        url = (
            "https://geocoding-api.open-meteo.com/v1/search?"
            + urlencode(parameters)
        )

        data = self.fetch_data(url)
        if data is None:
            return None
        return data.get("results", [])

    def get_weather(self, latitude, longitude):
        parameters = {
            "latitude": latitude,
            "longitude": longitude,
            "current": [
                "temperature_2m",
                "relative_humidity_2m",
                "apparent_temperature",
                "wind_speed_10m"
            ],
            "daily": [
                "temperature_2m_max",
                "temperature_2m_min",
                "temperature_2m_mean",
                "precipitation_sum"
            ],
            "timezone": "auto",
            "forecast_days": 7
        }

        url = (
            "https://api.open-meteo.com/v1/forecast?"
            + urlencode(parameters, doseq=True)
        )

        return self.fetch_data(url)
