import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import SupabaseVectorStore
from app.services.database import SupabaseSingleton
from dotenv import load_dotenv

load_dotenv()

class RagIngestor:
    @staticmethod
    def ingestar_reglamento(ruta_pdf: str):
        print(f"📄 Leyendo archivo: {ruta_pdf}...")
        
        # 1. Cargar el PDF
        loader = PyPDFLoader(ruta_pdf)
        documentos = loader.load()
        
        # 2. Partir el texto en 'chunks' (pedazos)
        # Usamos 1000 caracteres con un solapamiento de 200 para no cortar ideas a la mitad.
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        splits = text_splitter.split_documents(documentos)
        print(f"✂️  Documento dividido en {len(splits)} fragmentos.")

        # 3. Preparar los Embeddings (Usamos Google, que es gratis en el tier actual)
        # Nota: El modelo de embeddings de Google se llama 'models/embedding-001'
        embeddings = GoogleGenerativeAIEmbeddings(
            model="models/text-embedding-004",
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )

        # 4. Guardar en Supabase (Tabla 'documents')
        # SupabaseVectorStore maneja la conexión con pgvector automáticamente
        cliente_supabase = SupabaseSingleton.get_client()
        
        print("💾 Guardando vectores en Supabase (esto puede tardar unos segundos)...")
        
        vector_store = SupabaseVectorStore.from_documents(
            documents=splits,
            embedding=embeddings,
            client=cliente_supabase,
            table_name="documentos_condominio", # La tabla que creamos en el SQL inicial
            query_name="match_documents" # Nombre de la función de búsqueda (la crearemos ahora)
        )
        
        print("✅ ¡Ingesta completada! El reglamento ya es 'inteligente'.")

if __name__ == "__main__":
    # Script para ejecutar la ingesta manualmente
    # Asegúrate de poner el PDF en la carpeta raíz del proyecto
    RagIngestor.ingestar_reglamento("REGLAMENTO-MARIPOSAS.pdf")