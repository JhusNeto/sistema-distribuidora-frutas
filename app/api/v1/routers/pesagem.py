"""
Router para Pesagens
Endpoints para gerenciamento de pesagens
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID

from app.db.session import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.services.pesagem import PesagemService
from app.schemas.pesagem import (
    PesagemCreate, 
    PesagemUpdate, 
    PesagemRead,
    PesagemMobileCreate,
    PesagemMobileRead
)
from app.models.pesagem import StatusPesagem
from app.models.carga import Carga
from app.models.cliente import Cliente

router = APIRouter(prefix="/pesagens", tags=["pesagens"])


@router.get("", response_model=List[PesagemRead])
async def get_pesagens(
    status: Optional[StatusPesagem] = Query(None, description="Filtrar por status"),
    cliente_id: Optional[UUID] = Query(None, description="Filtrar por cliente"),
    carga_id: Optional[UUID] = Query(None, description="Filtrar por carga"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    order_by: Optional[str] = Query("created_at", description="Ordenar por (created_at, data)"),
    order_direction: Optional[str] = Query("desc", description="Direção (asc, desc)"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Lista pesagens
    
    Filtros disponíveis:
    - status: pendente, carregado, enviado
    - cliente_id: UUID do cliente
    - carga_id: UUID da carga
    - order_by: Campo para ordenar (created_at, data)
    - order_direction: Direção da ordenação (asc, desc)
    """
    service = PesagemService(db)
    
    # Aplicar filtros se fornecidos
    filters = {}
    if status:
        filters["status"] = status
    if cliente_id:
        filters["cliente_id"] = cliente_id
    if carga_id:
        filters["carga_id"] = carga_id
    
    pesagens = service.get_all(skip=skip, limit=limit, filters=filters)
    
    # Ordenar resultados
    if order_by == "created_at":
        pesagens.sort(key=lambda p: p.created_at, reverse=(order_direction == "desc"))
    elif order_by == "data":
        pesagens.sort(key=lambda p: p.data, reverse=(order_direction == "desc"))
    
    return pesagens


@router.get("/{pesagem_id}", response_model=PesagemRead)
async def get_pesagem(
    pesagem_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Obtém uma pesagem específica"""
    service = PesagemService(db)
    pesagem = service.get(pesagem_id)
    
    if not pesagem:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pesagem não encontrada"
        )
    
    return pesagem


@router.post("", response_model=PesagemRead, status_code=status.HTTP_201_CREATED)
async def create_pesagem(
    pesagem: PesagemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Cria uma nova pesagem
    
    Se operador_id não for fornecido, usa o usuário atual.
    """
    service = PesagemService(db, current_user.id)
    
    # Se operador_id não foi fornecido, usar o usuário atual
    if not pesagem.operador_id:
        pesagem_dict = pesagem.dict()
        pesagem_dict["operador_id"] = current_user.id
        pesagem = PesagemCreate(**pesagem_dict)
    
    return service.create(pesagem)


@router.post("/mobile", response_model=PesagemMobileRead, status_code=status.HTTP_201_CREATED)
async def create_pesagem_mobile(
    pesagem: PesagemMobileCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Cria uma nova pesagem via mobile/PWA
    
    Endpoint otimizado para uso mobile com campos essenciais.
    """
    from datetime import datetime
    from app.models.pesagem import Pesagem, StatusPesagem
    
    # Validar que carga existe e obter tipo de banana
    carga = db.query(Carga).filter(Carga.id == pesagem.carga_id).first()
    if not carga:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Carga não encontrada"
        )
    
    # Validar que cliente existe
    cliente = db.query(Cliente).filter(Cliente.id == pesagem.cliente_id).first()
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado"
        )
    
    # Criar pesagem
    service = PesagemService(db, current_user.id)
    from app.models.pesagem import StatusPesagem as StatusPesagemEnum
    
    pesagem_data = PesagemCreate(
        data=pesagem.data or datetime.utcnow(),
        cliente_id=pesagem.cliente_id,
        carga_id=pesagem.carga_id,
        quantidade_caixas=pesagem.quantidade_caixas,
        peso_total=pesagem.peso_total,
        destino=pesagem.destino,
        operador_id=current_user.id,
        status=StatusPesagemEnum.PENDENTE,
    )
    
    created = service.create(pesagem_data)
    
    # Retornar formato mobile com dados relacionados
    return PesagemMobileRead(
        id=created.id,
        cliente_id=created.cliente_id,
        cliente_nome=cliente.nome,
        carga_id=created.carga_id,
        tipo_banana=carga.tipo_banana.value,
        quantidade_caixas=created.quantidade_caixas,
        peso_total=created.peso_total,
        destino=created.destino,
        status=created.status.value,
        data=created.data,
        created_at=created.created_at,
        updated_at=created.updated_at,
    )


@router.put("/{pesagem_id}", response_model=PesagemRead)
async def update_pesagem(
    pesagem_id: UUID,
    pesagem: PesagemUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Atualiza uma pesagem"""
    service = PesagemService(db)
    updated = service.update(pesagem_id, pesagem)
    
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pesagem não encontrada"
        )
    
    return updated


@router.delete("/{pesagem_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_pesagem(
    pesagem_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Deleta uma pesagem"""
    service = PesagemService(db)
    success = service.delete(pesagem_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pesagem não encontrada"
        )

