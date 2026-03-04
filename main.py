from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List

app = FastAPI()

# ===== MODELOS =====

class Cliente(BaseModel):
    nombre: str
    comuna: str
    direccion: str

class Solicitud(BaseModel):
    salida: str
    clientes: List[Cliente]

# ===== RUTA PRINCIPAL =====

@app.get("/")
def root():
    return FileResponse("static/index.html")

# ===== GENERAR RUTA =====

@app.post("/generar_ruta")
def generar_ruta(datos: Solicitud):

    # Optimización básica (simulación)
    clientes_ordenados = sorted(
        datos.clientes,
        key=lambda x: (x.comuna.lower(), x.direccion.lower())
    )

    return {
        "salida": datos.salida,
        "ruta_optima": clientes_ordenados
    }