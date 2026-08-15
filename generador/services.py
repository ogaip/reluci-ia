import json
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "instagram": {"type": "string"},
        "historia": {"type": "string"},
        "shopify": {"type": "string"},
        "whatsapp": {"type": "string"},
        "beneficios": {
            "type": "array",
            "items": {"type": "string"},
        },
        "titulos_reel": {
            "type": "array",
            "items": {"type": "string"},
        },
        "hashtags": {
            "type": "array",
            "items": {"type": "string"},
            "minItems": 5,
            "maxItems": 5,
        },
    },
    "required": [
        "instagram",
        "historia",
        "shopify",
        "whatsapp",
        "beneficios",
        "titulos_reel",
        "hashtags",
    ],
}


def generar_contenido(producto):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "No se encontró la variable de entorno GEMINI_API_KEY")

    cliente = genai.Client(api_key=api_key)
    precio_formateado = f"{producto['precio']:,}".replace(",", ".")

    instrucciones = f"""
        Sos el asistente de contenido de RELUCI, una tienda online de Paraguay.
        Generá contenido comercial en español paraguayo, claro, natural y profesional.

        DATOS DEL PRODUCTO:
        - Nombre: {producto['nombre']}
        - Código: {producto['codigo']}
        - Precio: {precio_formateado} Gs.
        - Categoría: {producto['categoria']}
        - Características: {producto['caracteristicas']}

        REGLAS GENERALES:
        - Utilizá exclusivamente la información proporcionada.
        - No inventes características, materiales, accesorios, medidas, garantías, disponibilidad ni promociones.
        - No digas que el envío es gratis.
        - El texto para historia debe ser breve.
        - La descripción de Shopify debe ser informativa.
        - Generá exactamente tres beneficios.
        - Generá exactamente tres títulos para reels.

        FORMATO PARA INSTAGRAM:
        - Empezá con un título breve y llamativo.
        - Escribí una introducción corta centrada en el principal beneficio.
        - Mostrá exactamente tres beneficios, cada uno en una línea y comenzando con ✅.
        - Mostrá el precio en una línea separada y comenzando con 💰.
        - Mostrá el código en una línea separada y comenzando con 🔖.
        - Incluí exactamente: "🚚 Contamos con delivery (costo según zona)".
        - Incluí exactamente: "💵 Pagá al recibir".
        - Cerrá invitando a realizar el pedido por WhatsApp.
        - Separá las secciones mediante saltos de línea.
        - No incluyas hashtags dentro del campo instagram.
        - Utilizá pocos emojis, únicamente para organizar el texto.

        LLAMADA A WHATSAPP:
        - El campo whatsapp debe contener solamente una llamada a la acción breve.
        - Invitá a escribir por WhatsApp indicando el código del producto.
        - No simules una conversación.
        - No escribas desde la perspectiva del cliente.

        HASHTAGS:
        - Generá exactamente cinco hashtags.
        - Deben relacionarse con RELUCI, el producto, su categoría y Paraguay.
        - No repitas hashtags.
        """
    respuesta = cliente.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=instrucciones,
        config={
            "response_mime_type": "application/json",
            "response_json_schema": RESPONSE_SCHEMA,
        }
    )
    contenido_generado = json.loads(respuesta.text)

    return contenido_generado
