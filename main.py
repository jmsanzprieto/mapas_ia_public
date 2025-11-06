import os
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
import datetime

# --- Importaciones para Gemini (ACTIVO) ---
from google import genai
from google.genai import types

# --- Importaciones para OpenAI (COMENTADO) ---
# import openai 
# from openai import AsyncOpenAI # Usaremos el cliente asíncrono para FastAPI

# 1. Cargar variables de entorno del archivo .env
load_dotenv()

# 2. Obtener variables del entorno
# Es buena práctica mantener la API key de OpenAI también en el .env
IA_MODEL_NAME = os.getenv("IA_GENERATIVE_MODEL", "gemini-2.5-flash") 

# 3. Inicializar el cliente de IA
genai_client = None
# openai_client = None # COMENTADO: Cliente de OpenAI

# --- Inicialización de Gemini (ACTIVO) ---
try:
    # El SDK leerá automáticamente GEMINI_API_KEY del entorno
    genai_client = genai.Client()
    print(f"Cliente de Gemini inicializado con el modelo: {IA_MODEL_NAME}")
except Exception as e:
    print(f"ERROR: No se pudo inicializar el cliente de Gemini. ¿Está la clave 'GEMINI_API_KEY' en tu archivo .env?")
    print(f"Detalle del error: {e}")

# --- Inicialización de OpenAI (COMENTADO) ---
# try:
#     # El SDK leerá automáticamente OPENAI_API_KEY del entorno
#     # Nota: Puedes usar un modelo diferente, como "gpt-3.5-turbo"
#     openai_client = AsyncOpenAI() 
#     print(f"Cliente de OpenAI inicializado.")
# except Exception as e:
#     print(f"ADVERTENCIA: No se pudo inicializar el cliente de OpenAI. Detalle: {e}")


# 4. Inicializar FastAPI
app = FastAPI(title="App de Sitios de Interés con IA")

# --- Modelo de Pydantic para la Entrada (Sin Cambios) ---
class Coordenadas(BaseModel):
    lat: float
    lon: float

# Dia actual (para uso futuro, si es necesario)
dia_hoy = datetime.date.today()

# --- Función de Llamada a la IA Real (Modificada para Gemini y preparada para OpenAI) ---
async def obtener_intereses_con_ia(lat: float, lon: float) -> str:
    """Realiza la llamada al modelo de IA para obtener sitios de interés."""
    
    # --- PROMPT ÚNICO ---
   
    prompt = (
      f"Actúa como un guía turístico experto y conciso. Identifica la **población más cercana** a las coordenadas {lat}, {lon}. Luego, genera una **lista de 3 puntos** con los sitios turísticos, históricos o culturales más representativos de esa población.\n\n" \
f"**Formato estricto:** Tu respuesta debe ser **solo** una lista (numerada o con viñetas) de 3 elementos. Cada punto debe comenzar indicando el **Nombre de la población**, seguido del **Nombre del sitio** y una **descripción muy breve** de su interés. **No incluyas títulos, introducciones, ni conclusiones.**"
    )
    
    # ----------------------------------------------------
    # --- LÓGICA DE LLAMADA A GEMINI (ACTIVA) ---
    # ----------------------------------------------------
    if genai_client:
        try:
            response = genai_client.models.generate_content(
                model=IA_MODEL_NAME,
                contents=prompt,
            )
            return response.text
        except Exception as e:
            print(f"Excepción durante la llamada a Gemini: {e}")
            return f"Error en la llamada a la IA (Gemini). Inténtalo de nuevo. Detalle: {e}"
            
    # ----------------------------------------------------
    # --- LÓGICA DE LLAMADA A OPENAI (COMENTADA) ---
    # ----------------------------------------------------
    # elif openai_client:
    #     try:
    #         response = await openai_client.chat.completions.create(
    #             model="gpt-3.5-turbo", # Puedes cambiar a gpt-4o, etc.
    #             messages=[
    #                 {"role": "user", "content": prompt}
    #             ],
    #         )
    #         return response.choices[0].message.content
    #     except Exception as e:
    #         print(f"Excepción durante la llamada a OpenAI: {e}")
    #         return f"Error en la llamada a la IA (OpenAI). Inténtalo de nuevo. Detalle: {e}"

    # ----------------------------------------------------
    # --- FALLBACK ---
    # ----------------------------------------------------
    return "ERROR: La funcionalidad de IA no está disponible. Ningún cliente de IA está inicializado correctamente."

# --- Endpoint de la API (Sin Cambios en la Lógica) ---
@app.post("/api/intereses")
async def obtener_intereses(coords: Coordenadas):
    """
    Recibe coordenadas y devuelve sitios de interés generados por la IA.
    """
    print(f"Coordenadas recibidas: Lat={coords.lat}, Lon={coords.lon}")
    
    # Llama a la función de la IA
    respuesta_ia = await obtener_intereses_con_ia(coords.lat, coords.lon)
    
    return {"ubicacion": f"Lat: {coords.lat}, Lon: {coords.lon}", "intereses": respuesta_ia}

# --- Endpoint para servir la página HTML (Sin Cambios) ---
@app.get("/", response_class=HTMLResponse)
async def servir_mapa():
    try:
        with open("index.html", "r", encoding="utf-8") as f:
            html_content = f.read()
        return html_content
    except FileNotFoundError:
        return "<h1>Error</h1><p>El archivo index.html no se encuentra. Asegúrate de que esté en la misma carpeta.</p>"

# Para ejecutar: uvicorn main:app --reload