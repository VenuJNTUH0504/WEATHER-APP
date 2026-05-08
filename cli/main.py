from .weather import get_weather, get_forecast
from .formatter import format_weather, format_forecast
from .history import save_history
from colorama import Fore

print(Fore.CYAN + "=== WEATHER CLI APP ===")

cities = input(
    "Enter city names separated by commas: "
).split(",")

for city in cities:

    city = city.strip()

    weather_data = get_weather(city)

    if weather_data:

        format_weather(weather_data)

        forecast_data = get_forecast(city)

        if forecast_data:
            format_forecast(forecast_data)

        save_history(city)

    else:
        print(Fore.RED + f"Could not fetch data for {city}")