"""Service para Pesagem"""
from typing import List, Optional
from uuid import UUID
from sqlalchemy.orm import Session
from app.repositories.pesagem import PesagemRepository
from app.schemas.pesagem import PesagemCreate, PesagemUpdate
from app.models.pesagem import Pesagem
from app.core.audit import AuditService

class PesagemService:
    def __init__(self, db: Session, user_id: Optional[UUID] = None):
        self.repository = PesagemRepository(db)
        self.audit = AuditService(db)
        self.user_id = user_id
    
    def create(self, pesagem: PesagemCreate) -> Pesagem:
        pesagem_data = pesagem.dict()
        result = self.repository.create(pesagem_data)
        
        # Registrar auditoria
        if self.user_id:
            self.audit.log_create(
                entity_type="Pesagem",
                entity_id=result.id,
                user_id=self.user_id,
                data=pesagem_data
            )
        
        return result
    
    def get(self, id: UUID) -> Optional[Pesagem]:
        return self.repository.get(id)
    
    def get_all(self, skip: int = 0, limit: int = 100, filters: Optional[dict] = None) -> List[Pesagem]:
        return self.repository.get_all(skip, limit, filters)
    
    def update(self, id: UUID, pesagem: PesagemUpdate) -> Optional[Pesagem]:
        update_data = pesagem.dict(exclude_unset=True)
        return self.repository.update(id, update_data)
    
    def delete(self, id: UUID) -> bool:
        return self.repository.delete(id)
