# Fluxo Rápido de Pesagem - Documentação

## Objetivo

Criar um fluxo de pesagem otimizado para uso no galpão, com **mínimo de cliques** e **máxima velocidade**, sem atrapalhar o ritmo operacional.

## Características do Fluxo

### 1. Busca Rápida
- **Busca em tempo real** enquanto digita
- **Máximo 5 resultados** por busca (performance)
- **Filtro inteligente** por nome/tipo
- **Seleção com 1 clique**

### 2. Auto-Focus Sequencial
- Após selecionar cliente → foco automático em carga
- Após selecionar carga → foco automático em quantidade
- Após quantidade → foco automático em peso
- Fluxo natural de preenchimento

### 3. Atalhos de Teclado
- **Enter no campo quantidade** → vai para peso
- **Enter no campo peso** → salva automaticamente
- Reduz necessidade de tocar na tela

### 4. Interface Otimizada
- **Campos lado a lado** (Qtd e Peso) - menos scroll
- **Destino só aparece** quando cliente e carga selecionados
- **Feedback visual claro** (verde quando selecionado)
- **Botão salvar desabilitado** até campos completos

## Fluxo de Uso

### Passo a Passo

1. **Abrir página** → `/mobile/pesagem`
2. **Digite nome do cliente** → aparece lista filtrada
3. **Toque no cliente** → seleciona e vai para carga
4. **Digite fornecedor/tipo** → aparece lista filtrada
5. **Toque na carga** → seleciona e vai para quantidade
6. **Digite quantidade** → Enter (ou toque)
7. **Digite peso** → Enter (salva automaticamente)

### Tempo Estimado

- **Cliente**: ~3 segundos (digite + selecione)
- **Carga**: ~3 segundos (digite + selecione)
- **Quantidade**: ~2 segundos (digite + Enter)
- **Peso**: ~2 segundos (digite + Enter = salva)

**Total: ~10 segundos por pesagem**

## Endpoints de API

### GET /api/v1/clientes?ativo=true
Lista clientes ativos para seleção rápida.

**Resposta:**
```json
[
  {
    "id": "uuid",
    "nome": "Mercado Central",
    "tipo": "mercado",
    "ativo": true
  }
]
```

### GET /api/v1/cargas?status=em_estoque
Lista cargas em estoque para seleção.

**Resposta:**
```json
[
  {
    "id": "uuid",
    "fornecedor": "Fazenda ABC",
    "tipo_banana": "nanica",
    "quantidade_caixas": 100
  }
]
```

### POST /api/v1/pesagens/mobile
Cria pesagem via mobile (endpoint otimizado).

**Request:**
```json
{
  "cliente_id": "uuid",
  "carga_id": "uuid",
  "quantidade_caixas": 10,
  "peso_total": 250.50,
  "destino": "Rota Norte" // opcional
}
```

**Resposta:**
```json
{
  "id": "uuid",
  "cliente_id": "uuid",
  "cliente_nome": "Mercado Central",
  "carga_id": "uuid",
  "tipo_banana": "nanica",
  "quantidade_caixas": 10,
  "peso_total": 250.50,
  "destino": "Rota Norte",
  "status": "pendente",
  "data": "2025-12-10T14:30:00Z"
}
```

## Otimizações Implementadas

### Frontend
- ✅ Busca em tempo real (filtro instantâneo)
- ✅ Auto-focus sequencial
- ✅ Atalhos de teclado (Enter)
- ✅ Campos lado a lado (Qtd/Peso)
- ✅ Máximo 5 resultados por busca
- ✅ Feedback visual imediato
- ✅ Botão salvar inteligente

### Backend
- ✅ Endpoint mobile otimizado (`/pesagens/mobile`)
- ✅ Validação automática de carga/cliente
- ✅ Auditoria automática
- ✅ Operador automático (usuário atual)
- ✅ Status padrão (pendente)

## Métricas de Performance

### Cliques Necessários
- **Mínimo**: 6 cliques (selecionar cliente, carga, digitar qtd, digitar peso, salvar)
- **Com atalhos**: 4 cliques (selecionar cliente, carga, digitar qtd+Enter, digitar peso+Enter)

### Tempo de Preenchimento
- **Experiente**: ~8-10 segundos
- **Iniciante**: ~15-20 segundos

### Comparação com "Caderninho"
- **Caderninho**: ~30-45 segundos (escrever, calcular, conferir)
- **Sistema**: ~10 segundos
- **Ganho**: ~70% mais rápido

## Próximas Melhorias

### Fase 2
- [ ] Scanner de código de barras (cliente/carga)
- [ ] Clientes/cargas mais usados primeiro
- [ ] Histórico rápido (últimas pesagens)
- [ ] Modo offline (PWA com sync)

### Fase 3
- [ ] Integração com balança (peso automático)
- [ ] Reconhecimento de voz (comandos)
- [ ] Templates de pesagem (padrões)

## Acessos

- **Frontend**: `http://localhost:3000/mobile/pesagem`
- **API Docs**: `http://localhost:8000/docs`
- **Endpoint Mobile**: `POST /api/v1/pesagens/mobile`

