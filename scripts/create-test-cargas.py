#!/usr/bin/env python3
"""
Script para criar cargas de teste
Uso: python scripts/create-test-cargas.py
"""
import sys
import os
from decimal import Decimal

# Adiciona o diretório raiz ao path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.models.carga import Carga, TipoBanana, StatusCarga, EstadoMaturacao

def create_test_cargas():
    """Cria cargas de teste"""
    db: Session = SessionLocal()
    
    cargas_to_create = [
        {
            "fornecedor": "Fazenda São João",
            "fazenda": "Fazenda São João",
            "tipo_banana": "nanica",
            "qualidade_inicial": "A",
            "estado_maturacao": "verde",
            "quantidade_caixas": 100,
            "preco_compra": Decimal("25.50"),
            "status": "em_estoque",
        },
        {
            "fornecedor": "Fazenda Verde Vale",
            "fazenda": "Fazenda Verde Vale",
            "tipo_banana": "prata",
            "qualidade_inicial": "A",
            "estado_maturacao": "de_vez",
            "quantidade_caixas": 150,
            "preco_compra": Decimal("28.00"),
            "status": "em_estoque",
        },
        {
            "fornecedor": "Fazenda Banana Dourada",
            "fazenda": "Fazenda Banana Dourada",
            "tipo_banana": "maca",
            "qualidade_inicial": "B",
            "estado_maturacao": "verde",
            "quantidade_caixas": 80,
            "preco_compra": Decimal("22.75"),
            "status": "em_estoque",
        },
        {
            "fornecedor": "Fazenda Frutas Frescas",
            "fazenda": "Fazenda Frutas Frescas",
            "tipo_banana": "nanica",
            "qualidade_inicial": "A",
            "estado_maturacao": "madura",
            "quantidade_caixas": 120,
            "preco_compra": Decimal("26.00"),
            "status": "em_estoque",
        },
    ]
    
    created = []
    skipped = []
    
    try:
        for carga_data in cargas_to_create:
            # Verifica se carga similar já existe (mesmo fornecedor e data recente)
            # Por simplicidade, vamos criar todas
            # existing_carga = db.query(Carga).filter(...).first()
            
            # Cria nova carga
            carga = Carga(**carga_data)
            
            db.add(carga)
            db.commit()
            db.refresh(carga)
            
            created.append({
                **carga_data,
                "id": str(carga.id)
            })
            
            print(f"✅ Carga criada: {carga_data['fornecedor']} ({carga_data['tipo_banana']}) - {carga_data['quantidade_caixas']} caixas")
        
        print("\n" + "="*60)
        print("📋 RESUMO DE CARGAS DE TESTE")
        print("="*60)
        
        if created:
            print("\n✅ Cargas Criadas:")
            for carga in created:
                print(f"   • {carga['fornecedor']} ({carga['tipo_banana']}) - {carga['quantidade_caixas']} caixas")
        
        print("\n" + "="*60)
        print(f"✅ Total: {len(created)} cargas criadas")
        print("="*60)
        
    except Exception as e:
        db.rollback()
        print(f"❌ Erro ao criar cargas: {e}")
        import traceback
        traceback.print_exc()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    create_test_cargas()

