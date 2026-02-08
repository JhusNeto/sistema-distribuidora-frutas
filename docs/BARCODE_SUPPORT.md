# Suporte a Código de Barras - Estrutura Preparada

## Objetivo

Preparar estrutura para suporte futuro a código de barras, permitindo escanear cliente e carga rapidamente.

## Estrutura Criada

### Frontend

- **Hook**: `frontend/hooks/use-barcode-scanner.ts`
  - Hook preparado para integração futura
  - Suporta scanner físico, câmera, ou simulação via teclado
  - Função auxiliar para parse de códigos

### Formato de Código de Barras

```
CLIENTE-{uuid} ou CLIENTE-{nome}
CARGA-{uuid} ou CARGA-{fornecedor}
```

**Exemplos:**
- `CLIENTE-123e4567-e89b-12d3-a456-426614174000`
- `CLIENTE-Mercado Central`
- `CARGA-456e7890-e89b-12d3-a456-426614174001`
- `CARGA-Fazenda ABC`

## Como Funcionará (Futuro)

### Fluxo com Código de Barras

1. **Usuário escaneia código de cliente**
   - Sistema identifica tipo: `CLIENTE-...`
   - Busca cliente por UUID ou nome
   - Preenche automaticamente campo cliente

2. **Usuário escaneia código de carga**
   - Sistema identifica tipo: `CARGA-...`
   - Busca carga por UUID ou fornecedor
   - Preenche automaticamente campo carga

3. **Resto do fluxo normal**
   - Quantidade, peso, destino
   - Salvar

### Ganho de Velocidade

- **Sem código de barras**: ~10 segundos
- **Com código de barras**: ~5 segundos
- **Redução**: 50% no tempo

## Integração Futura

### Opção 1: Scanner Físico USB/Bluetooth
- Conectar scanner via USB ou Bluetooth
- Capturar eventos de teclado do scanner
- Processar código automaticamente

### Opção 2: Câmera do Dispositivo
- Usar biblioteca como `html5-qrcode` ou `zxing`
- Abrir câmera ao tocar botão
- Escanear QR code ou código de barras

### Opção 3: Simulação (Para Testes)
- Atalho de teclado: `Ctrl+S` (já implementado)
- Gera código de teste
- Permite testar fluxo sem hardware

## Endpoints de API Necessários (Futuro)

### GET /api/v1/clientes/search?q={code}
Busca cliente por código de barras (UUID ou nome).

### GET /api/v1/cargas/search?q={code}
Busca carga por código de barras (UUID ou fornecedor).

## Próximos Passos

1. ✅ Estrutura básica criada
2. ⏭️ Integrar hook na página de pesagem
3. ⏭️ Adicionar botão "Escanear" na interface
4. ⏭️ Implementar busca por código na API
5. ⏭️ Testar com scanner físico ou câmera

## Notas

- Estrutura preparada mas não ativa ainda
- Pode ser habilitada quando necessário
- Não interfere no fluxo atual
- Permite testes via simulação (Ctrl+S)

