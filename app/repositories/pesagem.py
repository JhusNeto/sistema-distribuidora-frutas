"""Repository para Pesagem"""
from typing import List, Optional
from uuid import UUID
from sqlalchemy.orm import Session
from sqlalchemy import desc
from app.models.pesagem import Pesagem, StatusPesagem
from app.repositories.base import BaseRepository

class PesagemRepository(BaseRepository[Pesagem]):
    def __init__(self, db: Session):
        super().__init__(Pesagem, db)
    
    def get_by_cliente(self, cliente_id: UUID) -> List[Pesagem]:
        return self.db.query(Pesagem).filter(Pesagem.cliente_id == cliente_id).all()
    
    def get_by_status(self, status: StatusPesagem) -> List[Pesagem]:
        return self.db.query(Pesagem).filter(Pesagem.status == status).all()
    
    def get_ultima_por_cliente_carga(
        self, 
        cliente_id: UUID, 
        carga_id: UUID
    ) -> Optional[Pesagem]:
        """Busca a última pesagem para um cliente e carga específicos"""
        return (
            self.db.query(Pesagem)
            .filter(
                Pesagem.cliente_id == cliente_id,
                Pesagem.carga_id == carga_id
            )
            .order_by(desc(Pesagem.created_at))
            .first()
        )
