import os
import google.generativeai as genai
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ Error: No se encontró GOOGLE_API_KEY en el archivo .env")
else:
    try:
        genai.configure(api_key=api_key)
        print("🔍 Consultando a Google qué modelos tienes disponibles...")
        print("-------------------------------------------------------")
        
        found_vision = False
        for m in genai.list_models():
            # Filtramos solo los que sirven para generar contenido (chat)
            if 'generateContent' in m.supported_generation_methods:
                print(f"✅ Disponible: {m.name}")
                if "flash" in m.name or "vision" in m.name:
                    found_vision = True

        print("-------------------------------------------------------")
        if not found_vision:
            print("⚠️ ADVERTENCIA: No veo modelos 'Flash' o 'Vision' en tu lista.")
            print("   Es posible que tu API Key tenga restricciones regionales o de proyecto.")
            
    except Exception as e:
        print(f"❌ Error conectando con Google: {e}")