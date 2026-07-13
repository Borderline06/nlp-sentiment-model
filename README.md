# 🏦 Análisis de Sentimientos con BETO - NeoBanco QA

Este repositorio contiene la API y la interfaz de usuario para un sistema de Análisis de Sentimientos en tiempo real. Utiliza un modelo Transformer preentrenado (BETO) para clasificar el feedback de usuarios en tres categorías: **Positivo, Neutral y Negativo**.

El sistema está diseñado para integrarse directamente con **Power BI**, permitiendo al equipo de QA detectar problemas en la aplicación (ej. fallos en el login) de manera automatizada a través de una Nube de Palabras.

## 🚀 Arquitectura del Proyecto

- **Backend:** FastAPI (Python)
- **Modelo NLP:** BETO (Hugging Face Transformers)
- **Frontend:** HTML, JavaScript nativo y Tailwind CSS
- **Data Pipeline:** Ingesta dinámica a un archivo CSV (`dashboard_data.csv`)
- **Visualización:** Power BI Desktop

---

## ⚙️ Requisitos Previos

Antes de ejecutar el proyecto, asegúrate de tener instalado:

- Python 3.8 o superior.
- Git.
- **[IMPORTANTE]** La carpeta con los pesos del modelo entrenado (`Final/`). Por restricciones de tamaño en GitHub (archivos pesados `.safetensors`), esta carpeta no está en el repositorio. Debes descargar el archivo `.zip` proporcionado por el equipo y descomprimirlo en la raíz del proyecto.

---

## 💻 Instrucciones de Instalación y Ejecución

Sigue estos pasos en tu terminal para levantar el servidor localmente:

1. **Clonar el repositorio y entrar a la carpeta:**

   ```bash
   git clone <URL_DEL_REPOSITORIO>
   cd nlp-sentiment-model

   ```

2. **Crear el entorno virtual:**

   ```bash
   py -m venv venv

   ```

3. **Activar el entorno virtual:**

   .\venv\Scripts\activate

4. **Instalar las dependencias del proyecto:**

   ```bash
   pip install -r requirements.txt

   ```

5. **Ejecutar el servidor local con FastAPI:**
   ```bash
   uvicorn main:app --reload
   ```

Una vez que el servidor esté corriendo, abre tu navegador y visita: http://127.0.0.1:8000 para interactuar con la interfaz del banco.
