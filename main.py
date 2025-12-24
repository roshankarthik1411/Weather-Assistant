# main.py
from utils.weather_assistant import WeatherAssistant

def main():
    assistant = WeatherAssistant(use_mock=True)

    cities = ["London", "New York", "Tokyo"]

    for city in cities:
        print(f"\nWeather for {city}")
        print("-" * 40)
        result = assistant.get_weather_insights(city)
        for k, v in result.items():
            print(f"{k}: {v}")

if __name__ == "__main__":
    main()
