"""Connect city search and current weather."""

from weather_api import WeatherAPI
from search_view import SearchView
from current_weather_view import CurrentWeatherView
from window_view import create_window, create_heading


class WeatherDashboard:
    def __init__(self):
        self.window = create_window()
        self.weather_api = WeatherAPI()
        create_heading(self.window)
        self.search_view = SearchView(self)
        self.search_view.create_search()
        self.search_view.create_suggestions()
        self.current_weather_view = CurrentWeatherView(self.window)

    def format_temperature(self, temperature):
        return f"{temperature:.1f} °C"

    def display_weather(self, city):
        self.search_view.show_message("")
        weather = self.weather_api.get_weather(city["latitude"], city["longitude"])
        if weather is None:
            self.search_view.show_message(f"Could not load weather for {city['name']}. Please try again.")
            return

        self.current_weather_view.show_weather(city, weather["current"], self.format_temperature)

    def run(self):
        self.window.mainloop()
