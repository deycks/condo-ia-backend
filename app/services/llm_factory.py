import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

class LLMFactory:
    @staticmethod
    def create_model(model_type: str = "smart"):
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY no encontrada en .env")
            
        # Usamos Gemini 2.5 Flash: Es multimodal (ve fotos), rápido y gratuito en el tier base.
        return ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0,
            google_api_key=api_key
        )