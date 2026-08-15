import os

from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("No se encontró la variable de entorno GEMINI_API_KEY en el archivo .env")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model= "gemini-3.5-flash-lite",
    contents = (
        "Responde unicamente con esta frase: "
        "GEMINI esta conectado correctamente con RELUCI"
    ),
)

print(response.text)