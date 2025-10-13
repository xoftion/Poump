import google.generativeai as genai
from app.core.config import settings

class GeminiContentGenerator:
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-pro')

    def generate_text(self, prompt: str) -> str:
        response = self.model.generate_content(prompt)
        return response.text

    def generate_image(self, prompt: str) -> str:
        # This is a placeholder for image generation.
        # Gemini Pro does not directly support image generation.
        # A different model or service would be needed for this.
        # For now, we will return a placeholder image URL.
        return f"https://via.placeholder.com/1080x1080.png?text={prompt.replace(' ', '+')}"

gemini_generator = GeminiContentGenerator(api_key=settings.GEMINI_API_KEY) if settings.GEMINI_API_KEY else None