from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline
import csv
import os
from datetime import datetime # NUEVO: Para alimentar Power BI con fechas

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# 1. Cargar el cerebro local
ruta_local = "./Final"
print("Iniciando motor BETO...")
tokenizer = AutoTokenizer.from_pretrained(ruta_local, local_files_only=True)
modelo = AutoModelForSequenceClassification.from_pretrained(ruta_local, local_files_only=True)

# NUEVO: max_length y truncation previenen crasheos si el usuario ingresa >512 tokens
clasificador = pipeline("text-classification", model=modelo, tokenizer=tokenizer, max_length=512, truncation=True)
traductor = {"LABEL_0": "Negativo", "LABEL_1": "Neutral", "LABEL_2": "Positivo"}

# 2. Preparar el archivo del Dashboard
archivo_csv = "dashboard_data.csv"
if not os.path.exists(archivo_csv):
    with open(archivo_csv, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp", "Texto", "Sentimiento", "Confianza"]) # NUEVA COLUMNA

# 3. Esquema de datos
class Resena(BaseModel):
    texto: str

# 4. Rutas (Endpoints)
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.post("/api/predict")
def predecir(resena: Resena):
    resultado = clasificador(resena.texto)[0]
    sentimiento = traductor[resultado['label']]
    confianza = round(resultado['score'] * 100, 2)
    
    # Capturamos la hora exacta de la interacción
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Ingesta de datos para el Dashboard
    with open(archivo_csv, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([fecha_actual, resena.texto, sentimiento, confianza])
        
    return {"sentimiento": sentimiento, "confianza": confianza}