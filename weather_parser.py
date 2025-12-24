# utils/weather_parser.py
class WeatherParser:
    REQUIRED_FIELDS = ["name", "sys", "weather", "main", "wind"]

    def parse(self, data: dict) -> dict:
        for field in self.REQUIRED_FIELDS:
            if field not in data:
                raise ValueError(f"Missing field: {field}")

        return {
            "city": data["name"],
            "country": data["sys"].get("country"),
            "temperature": data["main"].get("temp"),
            "feels_like": data["main"].get("feels_like"),
            "description": data["weather"][0].get("description"),
            "humidity": data["main"].get("humidity"),
            "wind_speed": data["wind"].get("speed"),
        }
