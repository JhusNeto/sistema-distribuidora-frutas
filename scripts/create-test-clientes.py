#!/usr/bin/env python3
"""
Script para criar clientes de teste
Uso: python scripts/create-test-clientes.py
"""
import sys
import os

# Adiciona o diretório raiz ao path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.models.cliente import Cliente, TipoCliente

def create_test_clientes():
    """Cria clientes de teste"""
    db: Session = SessionLocal()
    
    clientes_to_create = [
        {
            "nome": "Mercado Central",
            "tipo": TipoCliente.MERCADO,
            "cidade": "São Paulo",
            "bairro": "Centro",
            "telefone": "(11) 1234-5678",
            "ativo": True,
        },
        {
            "nome": "CEASA São Paulo",
            "tipo": TipoCliente.CEASA,
            "cidade": "São Paulo",
            "bairro": "Vila Leopoldina",
            "telefone": "(11) 2345-6789",
            "ativo": True,
        },
        {
            "nome": "Atacado Central",
            "tipo": TipoCliente.ATACADO,
            "cidade": "Guarulhos",
            "bairro": "Centro",
            "telefone": "(11) 3456-7890",
            "ativo": True,
        },
        {
            "nome": "Sacolão da Vila",
            "tipo": TipoCliente.SACOLAO,
            "cidade": "São Paulo",
            "bairro": "Vila Madalena",
            "telefone": "(11) 4567-8901",
            "ativo": True,
        },
        {
            "nome": "Mercado do Bairro",
            "tipo": TipoCliente.MERCADO,
            "cidade": "Osasco",
            "bairro": "Centro",
            "telefone": "(11) 5678-9012",
            "ativo": True,
        },
    ]
    
    created = []
    skipped = []
    
    try:
        for cliente_data in clientes_to_create:
            # Verifica se cliente já existe
            existing_cliente = db.query(Cliente).filter(
                Cliente.nome == cliente_data["nome"]
            ).first()
            
            if existing_cliente:
                print(f"⏭️  Cliente {cliente_data['nome']} já existe")
                skipped.append(cliente_data)
                continue
            
            # Cria novo cliente
            cliente = Cliente(**cliente_data)
            
            db.add(cliente)
            db.commit()
            db.refresh(cliente)
            
            created.append({
                **cliente_data,
                "id": str(cliente.id)
            })
            
            print(f"✅ Cliente criado: {cliente_data['nome']} ({cliente_data['tipo'].value})")
        
        print("\n" + "="*60)
        print("📋 RESUMO DE CLIENTES DE TESTE")
        print("="*60)
        
        if created:
            print("\n✅ Clientes Criados:")
            for cliente in created:
                print(f"   • {cliente['nome']} ({cliente['tipo'].value}) - {cliente.get('cidade', 'N/A')}")
        
        if skipped:
            print("\n⏭️  Clientes Já Existentes:")
            for cliente in skipped:
                print(f"   • {cliente['nome']}")
        
        print("\n" + "="*60)
        print(f"✅ Total: {len(created)} clientes criados")
        print("="*60)
        
    except Exception as e:
        db.rollback()
        print(f"❌ Erro ao criar clientes: {e}")
        import traceback
        traceback.print_exc()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    create_test_clientes()

