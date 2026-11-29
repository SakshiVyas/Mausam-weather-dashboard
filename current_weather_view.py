"""Display the current weather card"""

import tkinter as tk

from search_view import location_label
from ui_colours import CARD_COLOUR, PRIMARY_COLOUR, TEXT_COLOUR, SECONDARY_TEXT_COLOUR


class CurrentWeatherView:
    def __init__(self, parent):
        self.weather_card = tk.Frame(
            parent,
            bg=CARD_COLOUR,
            padx=30,
            pady=20
        )
        self.weather_card.pack(
            padx=40,
            pady=15,
            fill="x"
        )
        self.weather_label = tk.Label(
            self.weather_card,
            text="Search for a city to see its weather.",
            font=("Arial", 16),
            bg=CARD_COLOUR,
            fg=TEXT_COLOUR,
            justify="left",
            anchor="w"
        )
        self.weather_label.pack(fill="x")
        self.temperature_label = tk.Label(
            self.weather_card, font=("Arial", 32, "bold"), bg=CARD_COLOUR,
            fg=PRIMARY_COLOUR, anchor="w"
        )
        self.weather_details_label = tk.Label(
            self.weather_card, font=("Arial", 11), bg=CARD_COLOUR,
            fg=SECONDARY_TEXT_COLOUR, anchor="w", justify="left"
        )

    def show_weather(self, city, current, format_temperature):
        self.weather_label.config(
            text=location_label(city), font=("Arial", 16, "bold")
        )
        self.temperature_label.config(text=format_temperature(current["temperature_2m"]))
        self.temperature_label.pack(fill="x", pady=(8, 4))
        feels_like = format_temperature(current["apparent_temperature"])
        humidity = current["relative_humidity_2m"]
        wind_speed = current["wind_speed_10m"]
        self.weather_details_label.config(
            text=f"Feels like {feels_like}    •    Humidity {humidity}%    •    Wind {wind_speed} km/h"
        )
        self.weather_details_label.pack(fill="x")
