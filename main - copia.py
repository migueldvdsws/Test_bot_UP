import os
from fastapi import FastAPI
from pydantic import BaseModel
from google.genai import Client
from dotenv import load_dotenv

load_dotenv()

# Configuración del nuevo cliente
client = Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_ID = "gemini-2.5-flash"

app = FastAPI()

# Cargar el contexto de la universidad
# Asegúrate de que context.txt esté en la misma carpeta
with open("context.txt", "r", encoding="utf-8") as f:
    university_info = f.read()

class ChatRequest(BaseModel):
    message: str


@app.get("/chat")
async def chat(message: str): # Ahora el mensaje viene como parámetro de URL
    instruction = f"Eres un asistente de la Universidad del Pacífico. Usa este contexto: {university_info}"
    
    response = client.models.generate_content(
        model=MODEL_ID,
        config={'system_instruction': instruction}, # Solo si usas la Opción 1
        contents=[message] # Pasarlo como lista es más seguro
    )
    
    return {"response": response.text}

@app.get("/")
def health_check():
    return {"status": "online"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)