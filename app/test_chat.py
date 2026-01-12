import requests
import json

URL = "http://localhost:8000/api/v1/chat-reglamento"

# Pregunta sobre algo específico del PDF
pregunta = "¿Puedo sacar una copia de la llave del portón?" 
# O prueba: "¿Cuántas personas forman el comité?"

payload = {"pregunta": pregunta}

print(f"🗣️  Preguntando: {pregunta}")
response = requests.post(URL, json=payload)

if response.status_code == 200:
    data = response.json()
    print("\n🤖 Respuesta del Admin IA:")
    print("------------------------------------------------")
    print(data["respuesta"])
    print("------------------------------------------------")
else:
    print(f"❌ Error {response.status_code}: {response.text}")