import requests
from .config import API_KEY, BASE_URL

def get_weather(city):

    url = f"{BASE_URL}weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)

        if response.status_code != 200:
            return None

        return response.json()

    except requests.exceptions.RequestException:
        return None


def get_forecast(city):

    url = f"{BASE_URL}forecast?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)

        if response.status_code != 200:
            print(response.status_code)
            print(response.text)
            return None

        return response.json()

    except requests.exceptions.RequestException:
        
        return None