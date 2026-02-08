# Campos Essenciais - Tela Mobile de Pesagem

## Objetivo

Definir os campos essenciais para a tela mobile de pesagem, focando em facilitar o trabalho do operador no galpão sem atrapalhar o ritmo.

## Campos Essenciais

### 1. Cliente
- **Campo:** `cliente_id` (UUID)
- **Tipo:** Seleção (dropdown/search)
- **Obrigatório:** Sim
- **Descrição:** Cliente que receberá a pesagem
- **Fonte:** Tabela `clientes`
- **Filtros:** Apenas clientes ativos (`ativo = true`)

### 2. Tipo de Banana
- **Campo:** `tipo_banana` (Enum)
- **Tipo:** Seleção (dropdown)
- **Obrigatório:** Sim
- **Valores:** `nanica`, `prata`, `maca`, `outra`
- **Descrição:** Tipo de banana sendo pesada
- **Fonte:** Vem da `carga_id` selecionada, mas pode ser editável se necessário

### 3. Peso Total
- **Campo:** `peso_total` (Decimal)
- **Tipo:** Numérico (kg)
- **Obrigatório:** Sim
- **Validação:** `>= 0`
- **Descrição:** Peso total em quilogramas
- **Formato:** 2 casas decimais

### 4. Quantidade de Caixas
- **Campo:** `quantidade_caixas` (Integer)
- **Tipo:** Numérico inteiro
- **Obrigatório:** Sim
- **Validação:** `>= 1`
- **Descrição:** Número de caixas pesadas

### 5. Destino
- **Campo:** `destino` (String/Enum - a definir)
- **Tipo:** Seleção ou texto livre
- **Obrigatório:** Não (pode ser opcional inicialmente)
- **Descrição:** Destino da pesagem (pode ser rota, entrega, ou texto livre)
- **Nota:** Pode ser relacionado a `rota_id` ou `entrega_cliente_id` no futuro

## Campos Auxiliares (Opcionais para Mobile)

### Carga
- **Campo:** `carga_id` (UUID)
- **Obrigatório:** Sim (para rastreabilidade)
- **Descrição:** Carga de origem da pesagem
- **Filtros:** Apenas cargas com status `em_estoque`

### Data/Hora
- **Campo:** `data` (DateTime)
- **Obrigatório:** Sim
- **Default:** Data/hora atual
- **Descrição:** Data e hora da pesagem

### Status
- **Campo:** `status` (Enum)
- **Obrigatório:** Sim
- **Default:** `pendente`
- **Valores:** `pendente`, `carregado`, `enviado`

## Estrutura de Dados Mobile

### Schema Simplificado para Mobile

```python
class PesagemMobileCreate(BaseModel):
    """Schema simplificado para criação de pesagem via mobile"""
    cliente_id: UUID  # Cliente
    carga_id: UUID  # Carga (para obter tipo_banana)
    quantidade_caixas: int = Field(..., ge=1)  # Quantidade
    peso_total: Decimal = Field(..., ge=0)  # Peso
    destino: Optional[str] = None  # Destino (texto livre inicialmente)
    data: Optional[datetime] = None  # Opcional, usa data atual se não informado
```

### Schema de Resposta Mobile

```python
class PesagemMobileRead(BaseModel):
    """Schema simplificado para leitura de pesagem via mobile"""
    id: UUID
    cliente_nome: str  # Nome do cliente (para exibição)
    tipo_banana: str  # Tipo de banana
    quantidade_caixas: int
    peso_total: Decimal
    destino: Optional[str]
    status: str
    data: datetime
    created_at: datetime
```

## Fluxo de Uso no Mobile

1. **Selecionar Carga** → Mostra tipo de banana automaticamente
2. **Selecionar Cliente** → Lista de clientes ativos
3. **Informar Quantidade** → Número de caixas
4. **Informar Peso** → Peso total em kg
5. **Informar Destino** (opcional) → Texto livre ou seleção futura
6. **Salvar** → Cria pesagem com status `pendente`

## Considerações de UX Mobile

- **Campos grandes e fáceis de tocar** (botões de pelo menos 44x44px)
- **Validação em tempo real** (feedback visual imediato)
- **Salvamento rápido** (sem muitas telas intermediárias)
- **Modo offline** (PWA com sincronização posterior)
- **Scanner de código de barras** (futuro, para cliente/carga)

## Próximos Passos

1. ✅ Definir campos essenciais (este documento)
2. ⏭️ Criar schemas Pydantic otimizados para mobile
3. ⏭️ Criar endpoints de API para mobile
4. ⏭️ Preparar estrutura PWA
5. ⏭️ Criar tela mobile de pesagem

