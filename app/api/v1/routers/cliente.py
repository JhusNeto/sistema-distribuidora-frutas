"""
Router para Clientes
Endpoints para gerenciamento de clientes
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID

from app.db.session import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.services.cliente import ClienteService
from app.schemas.cliente import ClienteCreate, ClienteUpdate, ClienteRead

router = APIRouter(prefix="/clientes", tags=["clientes"])


@router.get("", response_model=List[ClienteRead])
async def get_clientes(
    ativo: Optional[bool] = Query(None, description="Filtrar por status ativo"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Lista clientes
    
    Filtros disponíveis:
    - ativo: true/false para filtrar por status
    """
    service = ClienteService(db, current_user.id)
    
    # Aplicar filtro de ativo se fornecido
    filters = {}
    if ativo is not None:
        filters["ativo"] = ativo
    
    return service.get_all(skip=skip, limit=limit, filters=filters)


@router.get("/{cliente_id}", response_model=ClienteRead)
async def get_cliente(
    cliente_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Obtém um cliente específico"""
    service = ClienteService(db, current_user.id)
    cliente = service.get(cliente_id)
    
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado"
        )
    
    return cliente


@router.post("", response_model=ClienteRead, status_code=status.HTTP_201_CREATED)
async def create_cliente(
    cliente: ClienteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Cria um novo cliente"""
    service = ClienteService(db, current_user.id)
    return service.create(cliente)


@router.put("/{cliente_id}", response_model=ClienteRead)
async def update_cliente(
    cliente_id: UUID,
    cliente: ClienteUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Atualiza um cliente"""
    service = ClienteService(db, current_user.id)
    updated = service.update(cliente_id, cliente)
    
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado"
        )
    
    return updated


@router.delete("/{cliente_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_cliente(
    cliente_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Deleta um cliente"""
    service = ClienteService(db, current_user.id)
    success = service.delete(cliente_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado"
        )

