from fastapi import FastAPI
from app.api.routes import router as api_router

app = FastAPI(title="Condominio AI Backend")

# Conectamos las rutas
app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def health_check():
    return {"status": "online", "system": "Condo AI 🏢"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)