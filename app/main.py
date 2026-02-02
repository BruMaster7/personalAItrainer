"""
Aplicación principal de FastAPI.
Configura CORS, registra routers y define eventos de ciclo de vida.
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base
from app.routers import auth, trainers, students, routines, exercises, telegram


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifecycle manager para la aplicación.
    
    Se ejecuta al inicio y al cierre de la aplicación.
    """
    # Startup: crear las tablas si no existen (para desarrollo)
    # En producción, usar Alembic para migraciones
    # Base.metadata.create_all(bind=engine)
    
    yield
    
    # Shutdown: limpiar recursos si es necesario
    pass


# Crear la aplicación FastAPI
app = FastAPI(
    title="PersonalTrAIner API",
    description="API de plataforma de entrenamiento físico con soporte multi-entrenador y chat por Telegram",
    version="1.0.0",
    lifespan=lifespan
)

# Configurar CORS (ajustar según necesidades)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar dominios permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar routers
app.include_router(auth.router)
app.include_router(trainers.router)
app.include_router(students.router)
app.include_router(routines.router)
app.include_router(exercises.router)
app.include_router(telegram.router)


@app.get("/")
def root():
    """Endpoint raíz con información básica."""
    return {
        "message": "PersonalTrAIner API",
        "version": "1.0.0",
        "docs": "/docs",
        "status": "running"
    }


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}
