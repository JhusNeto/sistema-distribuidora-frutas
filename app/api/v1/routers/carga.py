"""
Router para Cargas
Endpoints para gerenciamento de cargas
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID

from app.db.session import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.services.carga import CargaService
from app.schemas.carga import CargaCreate, CargaUpdate, CargaRead
from app.models.carga import StatusCarga

router = APIRouter(prefix="/cargas", tags=["cargas"])


@router.get("", response_model=List[CargaRead])
async def get_cargas(
    status: Optional[StatusCarga] = Query(None, description="Filtrar por status"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Lista cargas
    
    Filtros disponíveis:
    - status: em_estoque, encerrada
    """
    service = CargaService(db, current_user.id)
    
    # Aplicar filtro de status se fornecido
    filters = {}
    if status:
        filters["status"] = status
    
    return service.get_all(skip=skip, limit=limit, filters=filters)


@router.get("/{carga_id}", response_model=CargaRead)
async def get_carga(
    carga_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Obtém uma carga específica"""
    service = CargaService(db, current_user.id)
    carga = service.get(carga_id)
    
    if not carga:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Carga não encontrada"
        )
    
    return carga


@router.post("", response_model=CargaRead, status_code=status.HTTP_201_CREATED)
async def create_carga(
    carga: CargaCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Cria uma nova carga"""
    service = CargaService(db, current_user.id)
    return service.create(carga)


@router.put("/{carga_id}", response_model=CargaRead)
async def update_carga(
    carga_id: UUID,
    carga: CargaUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Atualiza uma carga"""
    service = CargaService(db, current_user.id)
    updated = service.update(carga_id, carga)
    
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Carga não encontrada"
        )
    
    return updated


@router.delete("/{carga_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_carga(
    carga_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Deleta uma carga"""
    service = CargaService(db, current_user.id)
    success = service.delete(carga_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Carga não encontrada"
        )

