<div align="center">

# ✨ RELUCI IA

### Generador inteligente de contenido comercial para RELUCI

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5-092E20?logo=django&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-API-8E75B2?logo=googlegemini&logoColor=white)
![Estado](https://img.shields.io/badge/estado-en%20desarrollo-D4A853)

Aplicación web desarrollada con Django para crear contenido comercial de los productos de **RELUCI** mediante inteligencia artificial.

</div>

El sistema recibe los datos de un producto y genera contenido organizado para Instagram, historias, Shopify, WhatsApp y reels. La integración utiliza la API de Gemini dentro de su nivel gratuito.

---

## 📑 Contenido

- [Funcionalidades](#-funcionalidades-actuales)
- [Tecnologías](#-tecnologías-utilizadas)
- [Funcionamiento](#-funcionamiento-general)
- [Estructura](#-estructura-del-proyecto)
- [Instalación](#-instalación-en-windows)
- [Requirements](#-uso-de-requirementstxt)
- [Configuración de Gemini](#-configuración-de-gemini)
- [Ejecución](#-ejecución-del-proyecto)
- [Uso](#-cómo-utilizar-la-aplicación)
- [Próximas mejoras](#-próximas-mejoras)

---

## 🚀 Funcionalidades actuales

- Formulario para ingresar nombre, código, precio, categoría y características del producto.
- Generación de contenido mediante `gemini-3.5-flash-lite`.
- Publicación formateada para el feed de Instagram.
- Texto breve para historias de Instagram.
- Descripción informativa para Shopify.
- Llamada a la acción para WhatsApp.
- Tres beneficios principales del producto.
- Tres títulos alternativos para reels.
- Cinco hashtags relacionados con el producto, RELUCI y Paraguay.
- Botones para copiar el contenido generado.
- Validación de los datos enviados mediante formularios de Django.
- Respuestas estructuradas mediante JSON Schema.

## 🛠️ Tecnologías utilizadas

- Python
- Django
- Google Gen AI SDK
- Gemini API
- python-dotenv
- HTML, CSS y JavaScript
- SQLite

## 🔄 Funcionamiento general

```text
Formulario HTML
      ↓ POST
Vista de Django
      ↓ validación
ProductoForm.cleaned_data
      ↓
Servicio de Gemini
      ↓ JSON estructurado
Plantilla de resultados
```

La aplicación no envía directamente `request.POST` a Gemini. Primero utiliza `ProductoForm` para validar y convertir los datos. Después, `services.py` construye las instrucciones, consulta el modelo y convierte la respuesta JSON en un diccionario de Python.

## 📁 Estructura del proyecto

```text
reluci-ia/
├── config/                     # Configuración general de Django
├── generador/                  # Aplicación generadora de contenido
│   ├── templates/
│   │   └── generador/
│   │       └── inicio.html
│   ├── forms.py                # Formulario y validaciones
│   ├── services.py             # Integración con Gemini
│   ├── urls.py                 # Rutas de la aplicación
│   └── views.py                # Procesamiento de GET y POST
├── .env                        # Clave privada; no se sube a Git
├── .gitignore
├── manage.py
└── requirements.txt
```

## ✅ Requisitos

- Python 3.13 o compatible.
- Una clave gratuita de Gemini API.
- Conexión a Internet para generar contenido.

---

## 💻 Instalación en Windows

### 1. Clonar el repositorio

```powershell
git clone URL_DEL_REPOSITORIO
cd reluci-ia
```

Si el proyecto ya se encuentra en tu computadora, entrá directamente en su carpeta.

### 2. Crear el entorno virtual

```powershell
py -m venv .venv
```

### 3. Activar el entorno

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar las dependencias del proyecto

```powershell
pip install -r requirements.txt
```

Este comando lee `requirements.txt` e instala automáticamente todas las librerías y versiones necesarias.

---

## 📦 Uso de `requirements.txt`

### ¿Qué es?

`requirements.txt` es la lista de dependencias necesarias para ejecutar el proyecto. Permite instalar en otra computadora las mismas librerías utilizadas durante el desarrollo.

### Crear el archivo por primera vez

Primero activá `.venv` y comprobá que las dependencias del proyecto estén instaladas:

```powershell
pip install django google-genai python-dotenv pillow
```

Luego generá el archivo:

```powershell
pip freeze > requirements.txt
```

El símbolo `>` toma la lista producida por `pip freeze` y la guarda dentro de `requirements.txt`.

### Instalar las dependencias en otra computadora

Después de clonar o descargar el proyecto, creá y activá un entorno virtual nuevo:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

No copies la carpeta `.venv` de una computadora a otra. El entorno debe crearse nuevamente y sus paquetes deben instalarse desde `requirements.txt`.

### Actualizar el archivo

Si agregás una dependencia nueva, por ejemplo:

```powershell
pip install nueva-libreria
```

volvé a generar la lista:

```powershell
pip freeze > requirements.txt
```

### Comprobar la instalación

```powershell
pip check
```

Si todo está correctamente instalado, debería aparecer:

```text
No broken requirements found.
```

También podés revisar las dependencias instaladas con:

```powershell
pip list
```

> Ejecutá los comandos de `pip` únicamente después de activar `.venv`. Así las dependencias quedan aisladas dentro del proyecto y no se mezclan con otras instalaciones de Python.

---

## 🔑 Configuración de Gemini

Creá un archivo `.env` en la raíz del proyecto:

```env
GEMINI_API_KEY=TU_CLAVE_PRIVADA
```

La clave debe permanecer privada. No debe copiarse en el código, publicarse en capturas ni subirse a GitHub.

El archivo `.gitignore` debe contener al menos:

```gitignore
.env
.venv/
__pycache__/
*.py[cod]
db.sqlite3
media/
.vscode/
```

## 🗄️ Preparar la base de datos

```powershell
py manage.py migrate
```

## ▶️ Ejecución del proyecto

```powershell
py manage.py runserver
```

Abrí en el navegador:

```text
http://127.0.0.1:8000/
```

## 🧭 Cómo utilizar la aplicación

1. Ingresá los datos reales del producto.
2. Verificá cuidadosamente las características antes de enviarlas.
3. Presioná **Generar contenido**.
4. Revisá el contenido generado.
5. Utilizá los botones para copiar la publicación deseada.

> La inteligencia artificial puede cometer errores. Todo contenido debe revisarse antes de publicarse, especialmente precios, materiales, medidas, disponibilidad y características.

## 🧩 Salida estructurada

Gemini devuelve un objeto JSON con una estructura controlada:

```json
{
  "instagram": "Texto para Instagram",
  "historia": "Texto para historia",
  "shopify": "Descripción para Shopify",
  "whatsapp": "Llamada a la acción",
  "beneficios": ["Beneficio 1", "Beneficio 2", "Beneficio 3"],
  "titulos_reel": ["Título 1", "Título 2", "Título 3"],
  "hashtags": ["#RELUCI", "#Producto", "#Categoria", "#Paraguay", "#HogarPy"]
}
```

`RESPONSE_SCHEMA` define la forma de la respuesta, mientras que las instrucciones enviadas al modelo controlan el contenido, el tono y las reglas comerciales de RELUCI.

## 📋 Reglas de contenido de RELUCI

- No inventar características, materiales, accesorios, medidas o promociones.
- No afirmar que el envío es gratis.
- Incluir: `Contamos con delivery (costo según zona)`.
- Indicar que el pago es al recibir.
- Mostrar el código del producto.
- Usar español paraguayo claro y natural.
- Mantener un estilo elegante, directo y comercial.

## 🛣️ Próximas mejoras

- Manejo amigable de errores de conexión y límites de la API.
- Indicador visual mientras se genera el contenido.
- Historial de productos y generaciones.
- Corrección y edición del contenido antes de copiarlo.
- Carga de fotografías de productos.
- Eliminación automática del fondo mediante herramientas locales.
- Creación de piezas 1:1 para el feed y 9:16 para historias.
- Plantillas visuales con la identidad de RELUCI.
- Pruebas automatizadas.

## 📌 Estado del proyecto

Proyecto en desarrollo. El generador de textos ya se encuentra funcional; el módulo de generación de piezas visuales será la siguiente etapa.
