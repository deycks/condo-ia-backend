from app.services.database import SupabaseSingleton
from app.schemas import DetalleGasto

class ExpenseService:
    @staticmethod
    def guardar_gasto_en_db(gasto: DetalleGasto, url_imagen: str = None):
        db = SupabaseSingleton.get_client()
        
        # Mapeamos el objeto Pydantic a un diccionario que coincida con tus columnas SQL
        datos_para_insertar = {
            "descripcion": ", ".join(gasto.items), # Convertimos la lista de items a un string
            "monto": gasto.total,
            "categoria": gasto.categoria,
            "proveedor": gasto.comercio,
            "fecha_gasto": gasto.fecha,
            "moneda": gasto.moneda,
            "ticket_imagen_url": url_imagen, # Por ahora nulo, luego pondremos la URL de S3
            "procesado_por_ia": True
        }

        try:
            # Insertamos en la tabla 'gastos' y retornamos los datos insertados
            response = db.table("gastos").insert(datos_para_insertar).execute()
            return response.data[0] # Retornamos el registro creado (con su ID)
        except Exception as e:
            print(f"Error guardando en BD: {e}")
            raise e