from langchain_google_genai import GoogleGenerativeAIEmbeddings
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

print(f"API Key loaded: {api_key[:5]}... (Length: {len(api_key)})")

try:
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/text-embedding-004",
        google_api_key=api_key
    )
    print("Generating embedding for 'test'...")
    res = embeddings.embed_query("test")
    print("Success! Embedding length:", len(res))
except Exception as e:
    print(f"Error generating embedding: {e}")
