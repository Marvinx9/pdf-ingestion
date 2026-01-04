from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

class GeminiTranslatorService:
    def __init__(self):
        self.client = genai.Client(
            api_key=os.getenv(Settings.GOOGLE_API_KEY)
        )

    def translate_to_pt_br(self, text: str) -> str:
        if not text.strip():
            return ""

        prompt = (
            "Traduza o texto abaixo para português do Brasil.\n"
            "Mantenha o significado original, sem resumir.\n\n"
            f"{text}"
        )

        response = self.client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        return response.text.strip()
