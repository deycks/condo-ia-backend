from fastapi import APIRouter, HTTPException
from app.schemas import AnalisisRequest, DetalleGasto
from app.services.vision_service import VisionService
from app.services.expense_service import ExpenseService # <--- Importamos el nuevo servicio
from app.schemas import AnalisisRequest, DetalleGasto, ChatRequest # <--- Agrega ChatRequest
from app.services.chat_service import ChatService # <--- Importa el nuevo servicio

router = APIRouter()

@router.post("/analizar-ticket", response_model=dict) # <--- Cambiamos el response model a dict para incluir el ID
def procesar_ticket(request: AnalisisRequest):
    try:
        print("📸 1. Analizando imagen con IA...")
        gasto_detectado = VisionService.analizar_ticket(request.imagen_base64, request.media_type)
        
        print(f"💾 2. Guardando gasto de {gasto_detectado.comercio} en Supabase...")
        gasto_guardado = ExpenseService.guardar_gasto_en_db(gasto_detectado)
        
        return {
            "mensaje": "Gasto procesado y guardado exitosamente",
            "db_id": gasto_guardado["id"], # El ID que generó Postgres
            "datos_analizados": gasto_detectado
        }

    except Exception as e:
        print(f"❌ Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/chat-reglamento")
def chatear_con_reglamento(request: ChatRequest):
    try:
        print(f"💬 Pregunta recibida: {request.pregunta}")
        respuesta = ChatService.responder_pregunta(request.pregunta)
        return {"respuesta": respuesta}
    except Exception as e:
        print(f"❌ Error en chat: {e}")
        raise HTTPException(status_code=500, detail=str(e))