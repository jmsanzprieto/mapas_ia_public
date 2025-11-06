# App de Sitios de Interés con IA

Aplicación web que utiliza inteligencia artificial (Gemini) para identificar y recomendar sitios turísticos, históricos y culturales cercanos a unas coordenadas geográficas específicas.
<img width="1219" height="1010" alt="guia" src="https://github.com/user-attachments/assets/fedd4475-c68c-4a70-bf90-0c677dbf1bdd" />

## Características

- **API REST** construida con FastAPI
- **Integración con IA**: Gemini (Google) para generar recomendaciones personalizadas
- **Interfaz web** con mapa interactivo
- **Respuestas contextualizadas**: Identifica la población más cercana y sugiere 3 puntos de interés

## Requisitos Previos

- Python 3.8 o superior
- Cuenta de Google Cloud con acceso a la API de Gemini
- API Key de Gemini

## Instalación

1. **Clonar o descargar el proyecto**

2. **Instalar dependencias**

```bash
pip install fastapi uvicorn python-dotenv google-genai pydantic
```

3. **Configurar variables de entorno**

Crear un archivo `.env` en la raíz del proyecto con el siguiente contenido:

```env
GEMINI_API_KEY=tu_clave_api_de_gemini_aqui
IA_GENERATIVE_MODEL=gemini-2.5-flash
```

## Ejecución

Para iniciar el servidor de desarrollo:

```bash
uvicorn main:app --reload
```

La aplicación estará disponible en:
- **Interfaz web**: http://localhost:8000
- **Documentación API**: http://localhost:8000/docs

## Endpoints de la API

### `GET /`
Sirve la interfaz web HTML con el mapa interactivo.

### `POST /api/intereses`
Recibe coordenadas y devuelve sitios de interés generados por IA.

**Request Body:**
```json
{
  "lat": 39.4699,
  "lon": -0.3763
}
```

**Response:**
```json
{
  "ubicacion": "Lat: 39.4699, Lon: -0.3763",
  "intereses": "1. Valencia - Ciudad de las Artes y las Ciencias...\n2. Valencia - Lonja de la Seda...\n3. Valencia - Catedral de Valencia..."
}
```

## Estructura del Proyecto

```
proyecto/
│
├── main.py          # Código principal de la aplicación
├── index.html       # Interfaz web (debe estar en la misma carpeta)
├── .env             # Variables de entorno (API keys)
├── .gitignore       # Archivos a ignorar en git
└── README.md        # Este archivo
```

## Cambiar a OpenAI

El código está preparado para funcionar con OpenAI. Para cambiar:

1. **Comentar** el código de Gemini y **descomentar** el de OpenAI
2. **Actualizar** el archivo `.env`:
```env
OPENAI_API_KEY=tu_clave_api_de_openai_aqui
```
3. **Instalar** el SDK de OpenAI:
```bash
pip install openai
```

## Seguridad

- **Nunca** subas el archivo `.env` a repositorios públicos
- Mantén tus API keys seguras y rotan periódicamente
- Considera implementar rate limiting en producción

## Notas

- El modelo por defecto es `gemini-2.5-flash`
- Las respuestas están optimizadas para ser concisas (3 puntos de interés)
- El formato de respuesta es personalizable modificando el prompt en la función `obtener_intereses_con_ia()`

## Licencia

Este proyecto es de código abierto y está disponible para uso educativo y personal.

