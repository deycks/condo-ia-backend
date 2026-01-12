from pydantic import BaseModel, Field
from typing import List, Optional

class DetalleGasto(BaseModel):
    comercio: str = Field(description="Nombre del establecimiento (ej. Home Depot)")
    fecha: str = Field(description="Fecha del ticket en formato YYYY-MM-DD")
    total: float = Field(description="Monto total del ticket")
    moneda: str = Field(description="Moneda del ticket (MXN, USD)", default="MXN")
    categoria: str = Field(description="Categoría sugerida: Mantenimiento, Limpieza, Seguridad")
    items: List[str] = Field(description="Lista breve de los artículos comprados")

class AnalisisRequest(BaseModel):
    imagen_base64: str = Field(description="String base64 de la imagen del ticket")
    media_type: str = Field(default="image/jpeg", description="MIME type del archivo (ej. image/jpeg, application/pdf)")

class ChatRequest(BaseModel):
    pregunta: str