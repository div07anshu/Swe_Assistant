from google import genai
from google.genai import types
from app.config import settings


class GeminiClient:
    def __init__(self, api_key: str, model_name: str = "gemini-3.8-flash"):
        self.client = genai.Client(api_key=api_key)
        self.model_name = model_name

    async def generate_response(
        self, prompt: str, system_instruction: str = None
    ) -> str:

        response = await self.client.aio.models.generate_content(
            model=self.model_name,
            contents=prompt,
            config=types.GenerateContentConfig(system_instruction=system_instruction),
        )

        return response.text


gemini_client = GeminiClient(api_key=settings.GEMINI_API_KEY)
