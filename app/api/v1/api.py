"""
Agregador de routers da API v1
"""
from fastapi import APIRouter
from app.api.v1.routers import health, auth, db_health, audit, cliente, carga, pesagem

api_router = APIRouter()

# Incluir todos os routers
api_router.include_router(health.router)
api_router.include_router(auth.router)
api_router.include_router(db_health.router)
api_router.include_router(audit.router)
api_router.include_router(cliente.router)
api_router.include_router(carga.router)
api_router.include_router(pesagem.router)

