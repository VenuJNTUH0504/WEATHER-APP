import os
import sys
from cli.weather import get_weather
from fastapi import FastAPI

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from weather import get_weather

app = FastAPI()

@app.get("/weather/{city}")

def weather(city: str):

    data = get_weather(city)

    if not data:
        return {"error": "City not found"}

    return {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "weather": data["weather"][0]["description"]
    }