from fastapi import FastAPI
from sqlmodel import SQLModel

from database import engine
from apis import producto_api, cliente_api   # ← AQUÍ SOLO SE AGREGA cliente_api
from schemas import Producto, Cliente        # ← SE AGREGA Cliente

def create_db_and_tables():
    """
    Función para crear la base de datos y las tablas al iniciar la aplicación.
    """
    print("Creando base de datos y tablas...")
    # SQLModel.metadata.create_all(engine) creará las tablas que ha "visto".
    # Al importar 'Producto' y 'Cliente' antes, nos aseguramos de que se creen.
    SQLModel.metadata.create_all(engine)
    print("¡Base de datos y tablas creadas con éxito!")

# Crea la aplicación FastAPI
app = FastAPI(
    title="API de Productos y Clientes",     
    description="Un API para gestionar productos y clientes.", 
    version="1.0.0"
)

@app.on_event("startup")
def on_startup():
    """
    Evento que se ejecuta al iniciar la aplicación.
    """
    create_db_and_tables()

# Incluye los routers (MISMO ORDEN, MISMA ESTRUCTURA)
app.include_router(producto_api.router)
app.include_router(cliente_api.router)

@app.get("/", tags=["Root"])
def read_root():
    """
    Endpoint raíz para verificar que la aplicación está funcionando.
    """
    return {"message": "¡Bienvenido a la API de Productos y Clientes!"}



