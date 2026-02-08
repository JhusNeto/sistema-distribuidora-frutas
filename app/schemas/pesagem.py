"""Schemas Pydantic para Pesagem"""
from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel, Field
from decimal import Decimal
from app.models.pesagem import StatusPesagem

class PesagemBase(BaseModel):
    data: datetime
    cliente_id: UUID
    carga_id: UUID
    quantidade_caixas: int = Field(..., ge=0)
    peso_total: Decimal = Field(..., ge=0)
    destino: Optional[str] = None
    operador_id: Optional[UUID] = None
    status: StatusPesagem = StatusPesagem.PENDENTE

class PesagemCreate(PesagemBase):
    pass

class PesagemUpdate(BaseModel):
    data: Optional[datetime] = None
    cliente_id: Optional[UUID] = None
    carga_id: Optional[UUID] = None
    quantidade_caixas: Optional[int] = Field(None, ge=0)
    peso_total: Optional[Decimal] = Field(None, ge=0)
    destino: Optional[str] = None
    operador_id: Optional[UUID] = None
    status: Optional[StatusPesagem] = None

class PesagemRead(PesagemBase):
    id: UUID
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True


# ============================================================================
# Schemas Otimizados para Mobile (PWA)
# ============================================================================

class PesagemMobileCreate(BaseModel):
    """
    Schema simplificado para criação de pesagem via mobile/PWA.
    Focado nos campos essenciais para não atrapalhar o ritmo do galpão.
    """
    cliente_id: UUID = Field(..., description="ID do cliente")
    carga_id: UUID = Field(..., description="ID da carga (para obter tipo de banana)")
    quantidade_caixas: int = Field(..., ge=1, description="Quantidade de caixas (mínimo 1)")
    peso_total: Decimal = Field(..., ge=0, decimal_places=2, description="Peso total em kg")
    destino: Optional[str] = Field(None, max_length=255, description="Destino da pesagem (texto livre)")
    data: Optional[datetime] = Field(None, description="Data/hora da pesagem (usa atual se não informado)")

    class Config:
        json_schema_extra = {
            "example": {
                "cliente_id": "123e4567-e89b-12d3-a456-426614174000",
                "carga_id": "123e4567-e89b-12d3-a456-426614174001",
                "quantidade_caixas": 10,
                "peso_total": 250.50,
                "destino": "Rota Norte - CEASA"
            }
        }


class PesagemMobileRead(BaseModel):
    """
    Schema simplificado para leitura de pesagem via mobile/PWA.
    Inclui informações relacionadas para facilitar exibição.
    """
    id: UUID
    cliente_id: UUID
    cliente_nome: str = Field(..., description="Nome do cliente (para exibição)")
    carga_id: UUID
    tipo_banana: str = Field(..., description="Tipo de banana (nanica, prata, maca, outra)")
    quantidade_caixas: int
    peso_total: Decimal
    destino: Optional[str]
    status: str = Field(..., description="Status da pesagem (pendente, carregado, enviado)")
    data: datetime
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174002",
                "cliente_id": "123e4567-e89b-12d3-a456-426614174000",
                "cliente_nome": "Mercado Central",
                "carga_id": "123e4567-e89b-12d3-a456-426614174001",
                "tipo_banana": "nanica",
                "quantidade_caixas": 10,
                "peso_total": 250.50,
                "destino": "Rota Norte - CEASA",
                "status": "pendente",
                "data": "2025-12-10T14:30:00Z",
                "created_at": "2025-12-10T14:30:00Z",
                "updated_at": "2025-12-10T14:30:00Z"
            }
        }
