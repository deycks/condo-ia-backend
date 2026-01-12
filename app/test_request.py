import requests
import base64
import json
import mimetypes

# CONFIGURACIÓN
IMAGEN_PATH = "ticket_prueba.pdf"  # <--- Pon aquí el nombre de una foto de ticket que tengas
URL = "http://localhost:8000/api/v1/analizar-ticket"

try:
    with open(IMAGEN_PATH, "rb") as image_file:
        base64_string = base64.b64encode(image_file.read()).decode('utf-8')

    # Detectar tipo de archivo automáticamente
    mime_type, _ = mimetypes.guess_type(IMAGEN_PATH)
    if not mime_type:
        mime_type = "image/jpeg"

    payload = {
        "imagen_base64": base64_string,
        "media_type": mime_type
    }
    
    print(f"📡 Enviando {IMAGEN_PATH} (MIME: {mime_type}) a la IA...")
    
    response = requests.post(URL, json=payload)
    
    if response.status_code == 200:
        print("\n✅ ÉXITO! La IA respondió:")
        print(json.dumps(response.json(), indent=2, ensure_ascii=False))
    else:
        print(f"\n❌ Error {response.status_code}: {response.text}")

except FileNotFoundError:
    print(f"⚠️ No encontré el archivo {IMAGEN_PATH}. Pon una foto de un ticket en la carpeta del proyecto.")