"""Start the Mausam desktop application"""

from weather_dashboard import WeatherDashboard


def main():
    dashboard = WeatherDashboard()
    dashboard.run()


if __name__ == "__main__":
    main()
