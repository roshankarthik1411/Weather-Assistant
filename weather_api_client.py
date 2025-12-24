# utils/weather_api_client.py
import os
import requests

class WeatherAPIClient:
    def __init__(self, use_mock: bool = True):
        self.use_mock = use_mock
        self.api_key = os.getenv("WEATHER_API_KEY")

    def fetch_weather(self, city: str) -> dict:
        if self.use_mock:
            return {
                "name": city,
                "sys": {"country": "GB"},
                "weather": [{"description": "clear sky"}],
                "main": {
                    "temp": 22.5,
                    "feels_like": 24.1,
                    "humidity": 65
                },
                "wind": {"speed": 3.6},
                "cod": 200
            }

        if not self.api_key:
            raise ValueError("WEATHER_API_KEY not set")

        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric"
        }

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
