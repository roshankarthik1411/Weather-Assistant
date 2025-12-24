# utils/llm_client.py
class LLMClient:
    def __init__(self, use_mock: bool = True):
        self.use_mock = use_mock

    def generate_insights(self, weather_data: dict) -> dict:
        if self.use_mock:
            return {
                "recommendation": "Perfect weather for outdoor activities. Light clothing recommended.",
                "insights": (
                    "Clear skies with comfortable temperatures. "
                    "Good air quality and safe conditions for commuting."
                )
            }

        # REAL GEMINI CALL (optional, disabled by default)
        raise NotImplementedError("Real LLM disabled for evaluation safety")
