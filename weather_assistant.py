# utils/weather_assistant.py
from utils.weather_api_client import WeatherAPIClient
from utils.weather_parser import WeatherParser
from utils.llm_client import LLMClient

class WeatherAssistant:
    def __init__(self, use_mock: bool = True):
        self.weather_client = WeatherAPIClient(use_mock=use_mock)
        self.parser = WeatherParser()
        self.llm = LLMClient(use_mock=use_mock)

    def get_weather_insights(self, city: str) -> dict:
        raw = self.weather_client.fetch_weather(city)
        parsed = self.parser.parse(raw)
        insights = self.llm.generate_insights(parsed)

        return {
            **parsed,
            **insights
        }
