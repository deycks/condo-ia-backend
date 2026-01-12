import os
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from app.services.database import SupabaseSingleton
from app.services.llm_factory import LLMFactory
from dotenv import load_dotenv

load_dotenv()

class ChatService:
    @staticmethod
    def responder_pregunta(pregunta: str) -> str:
        # 1. Configurar la conexión a la Vector DB
        embeddings = GoogleGenerativeAIEmbeddings(
            model="models/text-embedding-004",
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )
        
        cliente_supabase = SupabaseSingleton.get_client()
        
        # 2. RETRIEVAL (Búsqueda): Encontrar fragmentos relevantes con RPC directo
        print(f"🔍 Buscando en el reglamento: '{pregunta}'")
        
        # Generamos el vector de la pregunta
        vector_pregunta = embeddings.embed_query(pregunta)
        
        # Llamamos a la función postgres 'match_documents'
        try:
            response = cliente_supabase.rpc(
                "match_documents", 
                {
                    "query_embedding": vector_pregunta,
                    "match_threshold": 0.5, # Ajustar según necesidad
                    "match_count": 6 # User wanted 6
                }
            ).execute()
            
            docs_relevantes = response.data
        except Exception as e:
            print(f"Error buscando en Supabase: {e}")
            docs_relevantes = []

        # Debugging requested by user
        print(f"📄 Se encontraron {len(docs_relevantes)} fragmentos relevantes.")
        for i, doc in enumerate(docs_relevantes):
            content_preview = doc.get("content", "")[:100]
            print(f"   --- Fragmento {i+1} ---")
            print(f"   {content_preview}...")

        # Unimos el texto de los fragmentos encontrados
        contexto_texto = "\n\n".join([doc.get("content", "") for doc in docs_relevantes])
        
        if not contexto_texto:
            return "Lo siento, no encontré información en el reglamento sobre ese tema."

        # 3. AUGMENTATION (Generación): Crear la respuesta con IA
        llm = LLMFactory.create_model("smart")
        
        template = """
        Eres un administrador de condominio amable y profesional.
        [cite_start]Usa EXCLUSIVAMENTE el siguiente contexto del reglamento para responder la pregunta del vecino[cite: 7].
        Si la respuesta no está en el contexto, di que no lo sabes.
        
        Contexto del Reglamento:
        {contexto}
        
        Pregunta del Vecino: 
        {pregunta}
        
        Tu respuesta:
        """
        
        prompt = ChatPromptTemplate.from_template(template)
        chain = prompt | llm
        
        respuesta = chain.invoke({
            "contexto": contexto_texto,
            "pregunta": pregunta
        })
        
        return respuesta.content