"""Connect the parts of the weather app"""

import tkinter as tk

from chart_manager import ChartManager
from weather_api import WeatherAPI
from favourites import FavouritesManager
from forecast_view import show_forecast
from search_view import SearchView
from current_weather_view import CurrentWeatherView
from temperature import convert_temperature, format_temperature

from ui_colours import BACKGROUND_COLOUR, TEXT_COLOUR
from window_view import create_window, create_heading
from temperature_view import TemperatureView
from favourites_view import FavouritesView


class WeatherDashboard:
    def __init__(self):
        self.window = create_window()
        self.weather_api = WeatherAPI()
        self.favourites_manager = FavouritesManager()
        self.selected_city = None
        self.temperature_unit = "C"
        self.current_weather = None
        self.displayed_city = None

        create_heading(self.window)

        self.search_view = SearchView(self)
        self.search_view.create_search()
        self.temperature_view = TemperatureView(self)

        self.favourites_view = FavouritesView(self)

        self.search_view.create_suggestions()
        self.current_weather_view = CurrentWeatherView(self.window)

        self.forecast_frame = tk.Frame(self.window, bg=BACKGROUND_COLOUR)
        self.chart_frame = tk.Frame(self.window, bg=BACKGROUND_COLOUR)
        self.chart_manager = ChartManager(self.chart_frame)

    def make_button(self, parent, text, command, background):
        button = tk.Label(parent, text=text, font=("Arial", 12), bg=background,
                          fg=TEXT_COLOUR, padx=12, pady=6, takefocus=True,
                          relief="raised", borderwidth=1)

        def activate(event):
            command()

        for event in ("<Button-1>", "<Return>", "<space>"):
            button.bind(event, activate)
        return button

    def format_temperature(self, temperature):
        return format_temperature(temperature, self.temperature_unit)

    def set_temperature_unit(self, unit):
        if unit == self.temperature_unit:
            return
        self.temperature_unit = unit
        self.temperature_view.update_buttons(self.temperature_unit)
        if self.current_weather is not None:
            self.show_weather(self.displayed_city, self.current_weather)

    def display_weather(self, city):
        self.search_view.show_message("")
        weather = self.weather_api.get_weather(city["latitude"], city["longitude"])
        if weather is None:
            self.search_view.show_message(f"Could not load weather for {city['name']}. Please try again.")
            return

        self.current_weather = weather
        self.displayed_city = city
        self.show_weather(city, weather)

    def show_weather(self, city, weather):
        self.current_weather_view.show_weather(city, weather["current"], self.format_temperature)

        daily = weather["daily"]

        show_forecast(self.forecast_frame, daily, self.format_temperature)

        self.forecast_frame.pack(padx=40, pady=10, fill="x")

        # Preserve the Celsius values for subsequent unit changes.
        chart_daily = dict(daily)
        chart_daily["temperature_2m_mean"] = [
            convert_temperature(value, self.temperature_unit)
            for value in daily["temperature_2m_mean"]
        ]
        self.chart_manager.update_chart(chart_daily, self.temperature_unit)
        self.chart_frame.pack(padx=40, pady=10, fill="x")

    def run(self):
        self.window.mainloop()
