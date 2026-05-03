import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from google.genai import Client
from dotenv import load_dotenv

load_dotenv()

# Configuración del cliente
# Nota: "gemini-2.5-flash" no existe aún, usa "gemini-1.5-flash"
client = Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL_ID = "gemini-2.5-flash"

app = FastAPI()

# 1. Montar la carpeta para archivos estáticos (HTML/CSS/JS)
# Creamos la carpeta 'static' si no existe
if not os.path.exists("static"):
    os.makedirs("static")

app.mount("/static", StaticFiles(directory="static"), name="static")

with open("context.txt", "r", encoding="utf-8") as f:
    university_info = f.read()

# Ruta para el Chatbot
@app.get("/chat")
async def chat(message: str):
    instruction = f"Eres un asistente de la Universidad del Pacífico. Usa este contexto: {university_info}"
    
    response = client.models.generate_content(
        model=MODEL_ID,
        config={'system_instruction': instruction},
        contents=[message]
    )
    return {"response": response.text}

# 2. Ruta principal que carga la interfaz visual
@app.get("/")
async def get_index():
    return FileResponse("static/index.html")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)