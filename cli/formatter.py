from colorama import Fore, Style, init
from datetime import datetime

init(autoreset=True)

def format_weather(data):

    city = data["name"]
    country = data["sys"]["country"]

    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]

    weather = data["weather"][0]["description"]
    wind = data["wind"]["speed"]

    sunrise = datetime.fromtimestamp(
        data["sys"]["sunrise"]
    ).strftime('%I:%M %p')

    sunset = datetime.fromtimestamp(
        data["sys"]["sunset"]
    ).strftime('%I:%M %p')

    print(Fore.CYAN + "\n===== WEATHER REPORT =====")

    print(Fore.GREEN + f"City: {city}, {country}")
    print(Fore.YELLOW + f"Temperature: {temp}°C")
    print(Fore.BLUE + f"Weather: {weather}")
    print(Fore.MAGENTA + f"Humidity: {humidity}%")
    print(Fore.WHITE + f"Wind Speed: {wind} m/s")

    print(Fore.LIGHTYELLOW_EX + f"Sunrise: {sunrise}")
    print(Fore.LIGHTRED_EX + f"Sunset: {sunset}")


def format_forecast(data):

    print(Fore.CYAN + "\n===== 5 DAY FORECAST =====")

    forecasts = data["list"][:5]

    for item in forecasts:

        date = item["dt_txt"]

        temp = item["main"]["temp"]

        weather = item["weather"][0]["description"]

        print(Fore.GREEN + f"{date}")
        print(Fore.YELLOW + f"Temp: {temp}°C")
        print(Fore.BLUE + f"Weather: {weather}")
        print("-" * 30)