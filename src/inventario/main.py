# src/main.py
from fastapi import FastAPI
from src.routes import routes
from src.database.db import init_db

app = FastAPI(
    title="Sistema de Reservas de Habitaciones",
    description="API para la gestión de reservas, usuarios y habitaciones.",
    version="1.0.0"
)

# Inicializar base de datos
init_db()

# Incluir rutas
app.include_router(routes.router)

@app.get("/")
def home():
    return {"mensaje": "Bienvenido al sistema de reservas - FastAPI listo 🔥"}
