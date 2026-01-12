from langchain_core.messages import HumanMessage
from app.services.llm_factory import LLMFactory
from app.schemas import DetalleGasto

class VisionService:
    @staticmethod
    def analizar_ticket(imagen_base64: str, media_type: str = "image/jpeg") -> DetalleGasto:
        # 1. Obtenemos el modelo (Gemini)
        llm = LLMFactory.create_model("smart")
        
        # 2. Configuramos la salida estructurada (JSON forzado)
        structured_llm = llm.with_structured_output(DetalleGasto)

        # 3. Limpieza de base64 (si viene con encabezado de navegador)
        if "base64," in imagen_base64:
            imagen_base64 = imagen_base64.split("base64,")[1]

        # 4. Construimos el mensaje para Gemini
        mensaje = HumanMessage(
            content=[
                {"type": "text", "text": "Analiza este documento o imagen de un ticket de compra. Extrae los datos solicitados. Si la imagen no es clara, haz tu mejor estimación."},
                {
                    "type": "image_url", 
                    "image_url": {"url": f"data:{media_type};base64,{imagen_base64}"}
                },
            ]
        )
        
        # 5. Invocamos a la IA
        return structured_llm.invoke([mensaje])