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
        print("🔍 Consultando modelos disponibles con tu API key...")
        print("=" * 70)
        
        vision_models = []
        for m in genai.list_models():
            # Filtramos solo los que sirven para generar contenido
            if 'generateContent' in m.supported_generation_methods:
                print(f"✅ {m.name}")
                print(f"   Métodos: {', '.join(m.supported_generation_methods)}")
                if "vision" in m.name.lower() or "flash" in m.name.lower() or "pro" in m.name.lower():
                    vision_models.append(m.name)
                print()

        print("=" * 70)
        print(f"\n📸 Modelos recomendados para visión (total: {len(vision_models)}):")
        for model in vision_models:
            print(f"   • {model}")
            
    except Exception as e:
        print(f"❌ Error conectando con Google: {e}")
        print("\nPosibles causas:")
        print("1. API Key inválida o expirada")
        print("2. Restricciones regionales en tu cuenta")
        print("3. Proyecto de Google Cloud no configurado correctamente")
