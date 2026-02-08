"use client"

import { useState, useEffect, useRef } from "react"
import { useRouter } from "next/navigation"
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query"
import { Scale, Package, User, MapPin, Save, X, Search, Zap, History, Repeat } from "lucide-react"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Card } from "@/components/ui/card"
import { api } from "@/services/api"
import { useAuthStore } from "@/store/auth.store"

interface Cliente {
  id: string
  nome: string
  tipo: string
}

interface Carga {
  id: string
  fornecedor: string
  tipo_banana: string
  quantidade_caixas: number
}

interface PesagemForm {
  cliente_id: string
  carga_id: string
  quantidade_caixas: string
  peso_total: string
  destino: string
}

interface UltimaPesagem {
  quantidade_caixas: number
  peso_total: number
  destino: string | null
}

/**
 * Página Mobile de Pesagem - Fluxo Rápido
 * 
 * Otimizado para:
 * - Mínimo de cliques (busca rápida, seleção direta)
 * - Uso com luvas (botões grandes, mínimo 56x56px)
 * - Ambiente sujo (alto contraste, fácil limpeza visual)
 * - Suor (superfícies grandes, fácil toque)
 * - Fluxo rápido sem atrapalhar o ritmo do galpão
 * - Ações rápidas e preenchimento automático inteligente
 */
export default function PesagemMobilePage() {
  const router = useRouter()
  const queryClient = useQueryClient()
  const { user } = useAuthStore()
  
  // Refs para auto-focus
  const clienteSearchRef = useRef<HTMLInputElement>(null)
  const cargaSearchRef = useRef<HTMLInputElement>(null)
  const quantidadeRef = useRef<HTMLInputElement>(null)
  const pesoRef = useRef<HTMLInputElement>(null)
  
  const [form, setForm] = useState<PesagemForm>({
    cliente_id: "",
    carga_id: "",
    quantidade_caixas: "",
    peso_total: "",
    destino: "",
  })
  
  const [selectedCliente, setSelectedCliente] = useState<Cliente | null>(null)
  const [selectedCarga, setSelectedCarga] = useState<Carga | null>(null)
  const [clienteSearch, setClienteSearch] = useState("")
  const [cargaSearch, setCargaSearch] = useState("")
  const [showClienteList, setShowClienteList] = useState(false)
  const [showCargaList, setShowCargaList] = useState(false)
  const [ultimaPesagem, setUltimaPesagem] = useState<UltimaPesagem | null>(null)
  const [showQuickActions, setShowQuickActions] = useState(false)

  // Buscar clientes ativos
  const { data: clientes = [] } = useQuery<Cliente[]>({
    queryKey: ["clientes", "ativos"],
    queryFn: async () => {
      const response = await api.get("/clientes?ativo=true")
      return response.data
    },
  })

  // Buscar cargas em estoque
  const { data: cargas = [] } = useQuery<Carga[]>({
    queryKey: ["cargas", "estoque"],
    queryFn: async () => {
      const response = await api.get("/cargas?status=em_estoque")
      return response.data
    },
  })

  // Buscar última pesagem quando cliente e carga são selecionados
  const { data: historicoPesagens = [] } = useQuery({
    queryKey: ["pesagens", "historico", form.cliente_id, form.carga_id],
    queryFn: async () => {
      if (!form.cliente_id || !form.carga_id) return []
      const response = await api.get(
        `/pesagens?cliente_id=${form.cliente_id}&carga_id=${form.carga_id}&limit=5`
      )
      return response.data
    },
    enabled: !!form.cliente_id && !!form.carga_id,
  })

  // Filtrar clientes por busca
  const filteredClientes = clientes.filter((c) =>
    c.nome.toLowerCase().includes(clienteSearch.toLowerCase())
  )

  // Filtrar cargas por busca
  const filteredCargas = cargas.filter((c) =>
    c.fornecedor.toLowerCase().includes(cargaSearch.toLowerCase()) ||
    c.tipo_banana.toLowerCase().includes(cargaSearch.toLowerCase())
  )

  // Quando histórico carregar, definir última pesagem
  useEffect(() => {
    if (historicoPesagens.length > 0) {
      const ultima = historicoPesagens[0]
      setUltimaPesagem({
        quantidade_caixas: ultima.quantidade_caixas,
        peso_total: parseFloat(ultima.peso_total),
        destino: ultima.destino,
      })
      setShowQuickActions(true)
    } else {
      setUltimaPesagem(null)
      setShowQuickActions(false)
    }
  }, [historicoPesagens])

  // Criar pesagem
  const createPesagem = useMutation({
    mutationFn: async (data: any) => {
      const response = await api.post("/pesagens/mobile", data)
      return response.data
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["pesagens"] })
      // Limpar formulário
      resetForm()
      // Feedback visual
      alert("✅ Pesagem registrada!")
      // Auto-focus no primeiro campo para próxima pesagem
      setTimeout(() => {
        clienteSearchRef.current?.focus()
      }, 100)
    },
    onError: (error: any) => {
      alert(`❌ Erro: ${error.response?.data?.detail || "Erro ao salvar"}`)
    },
  })

  const resetForm = () => {
    setForm({
      cliente_id: "",
      carga_id: "",
      quantidade_caixas: "",
      peso_total: "",
      destino: "",
    })
    setSelectedCliente(null)
    setSelectedCarga(null)
    setClienteSearch("")
    setCargaSearch("")
    setShowClienteList(false)
    setShowCargaList(false)
    setUltimaPesagem(null)
    setShowQuickActions(false)
  }

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    
    if (!form.cliente_id || !form.carga_id || !form.quantidade_caixas || !form.peso_total) {
      alert("⚠️ Preencha todos os campos obrigatórios")
      return
    }

    createPesagem.mutate({
      cliente_id: form.cliente_id,
      carga_id: form.carga_id,
      quantidade_caixas: parseInt(form.quantidade_caixas),
      peso_total: parseFloat(form.peso_total),
      destino: form.destino || null,
      data: new Date().toISOString(),
    })
  }

  const handleClienteSelect = (cliente: Cliente) => {
    setSelectedCliente(cliente)
    setForm({ ...form, cliente_id: cliente.id })
    setClienteSearch(cliente.nome)
    setShowClienteList(false)
    // Auto-focus no próximo campo
    setTimeout(() => {
      cargaSearchRef.current?.focus()
    }, 100)
  }

  const handleCargaSelect = (carga: Carga) => {
    setSelectedCarga(carga)
    setForm({ ...form, carga_id: carga.id })
    setCargaSearch(`${carga.fornecedor} - ${carga.tipo_banana}`)
    setShowCargaList(false)
    // Auto-focus no próximo campo
    setTimeout(() => {
      quantidadeRef.current?.focus()
    }, 100)
  }

  // Ação rápida: Usar última pesagem
  const handleUseLastPesagem = () => {
    if (ultimaPesagem) {
      setForm({
        ...form,
        quantidade_caixas: ultimaPesagem.quantidade_caixas.toString(),
        peso_total: ultimaPesagem.peso_total.toString(),
        destino: ultimaPesagem.destino || "",
      })
      // Focar no peso para ajuste rápido
      setTimeout(() => {
        pesoRef.current?.focus()
        pesoRef.current?.select()
      }, 100)
    }
  }

  // Ação rápida: Repetir mesma quantidade
  const handleRepeatQuantidade = () => {
    if (ultimaPesagem) {
      setForm({
        ...form,
        quantidade_caixas: ultimaPesagem.quantidade_caixas.toString(),
      })
      quantidadeRef.current?.focus()
      quantidadeRef.current?.select()
    }
  }

  // Atalhos de teclado
  useEffect(() => {
    const handleKeyPress = (e: KeyboardEvent) => {
      // Enter no campo de quantidade vai para peso
      if (e.key === "Enter" && document.activeElement === quantidadeRef.current) {
        e.preventDefault()
        pesoRef.current?.focus()
      }
      // Enter no campo de peso salva
      if (e.key === "Enter" && document.activeElement === pesoRef.current) {
        e.preventDefault()
        if (form.cliente_id && form.carga_id && form.quantidade_caixas && form.peso_total) {
          handleSubmit(e as any)
        }
      }
      // Atalho: 'r' para repetir última pesagem (quando há histórico)
      if (e.key === "r" && ultimaPesagem && !e.ctrlKey && !e.metaKey) {
        const target = e.target as HTMLElement
        if (target.tagName !== "INPUT" && target.tagName !== "TEXTAREA") {
          e.preventDefault()
          handleUseLastPesagem()
        }
      }
    }

    window.addEventListener("keydown", handleKeyPress)
    return () => window.removeEventListener("keydown", handleKeyPress)
  }, [form, ultimaPesagem])

  // Auto-focus no primeiro campo ao carregar
  useEffect(() => {
    if (!selectedCliente && !showClienteList) {
      setTimeout(() => {
        clienteSearchRef.current?.focus()
      }, 300)
    }
  }, [])

  return (
    <div className="min-h-screen bg-gray-50 pb-8">
      {/* Header */}
      <div className="bg-blue-600 text-white p-6 shadow-lg sticky top-0 z-10">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-2xl font-bold flex items-center gap-2">
              <Zap className="h-6 w-6" />
              Pesagem Rápida
            </h1>
            <p className="text-blue-100 text-sm mt-1">Fluxo otimizado - mínimo de cliques</p>
          </div>
          <Button
            variant="ghost"
            size="lg"
            className="text-white hover:bg-blue-700 h-14 w-14 rounded-full"
            onClick={() => router.push("/dashboard")}
          >
            <X className="h-6 w-6" />
          </Button>
        </div>
      </div>

      {/* Ações Rápidas - Aparece quando há histórico */}
      {showQuickActions && ultimaPesagem && (
        <div className="p-4 bg-yellow-50 border-b-2 border-yellow-300">
          <div className="flex items-center justify-between mb-2">
            <div className="flex items-center gap-2">
              <History className="h-5 w-5 text-yellow-700" />
              <span className="font-semibold text-yellow-900">Última pesagem:</span>
            </div>
            <span className="text-sm text-yellow-700">
              {ultimaPesagem.quantidade_caixas} caixas - {ultimaPesagem.peso_total} kg
            </span>
          </div>
          <div className="flex gap-2">
            <Button
              type="button"
              variant="outline"
              className="flex-1 h-12 bg-white border-2 border-yellow-400 text-yellow-900 hover:bg-yellow-100"
              onClick={handleUseLastPesagem}
            >
              <Repeat className="h-4 w-4 mr-2" />
              Usar Última
            </Button>
            <Button
              type="button"
              variant="outline"
              className="flex-1 h-12 bg-white border-2 border-yellow-400 text-yellow-900 hover:bg-yellow-100"
              onClick={handleRepeatQuantidade}
            >
              <Package className="h-4 w-4 mr-2" />
              Mesma Qtd
            </Button>
          </div>
        </div>
      )}

      {/* Formulário */}
      <form onSubmit={handleSubmit} className="p-4 space-y-4">
        {/* Cliente - Busca Rápida */}
        <Card className="p-4 bg-white shadow-md">
          <Label htmlFor="cliente" className="text-lg font-semibold mb-2 block flex items-center gap-2">
            <User className="h-5 w-5 text-blue-600" />
            Cliente *
          </Label>
          {!selectedCliente ? (
            <>
              <div className="relative">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-5 w-5 text-gray-400" />
                <Input
                  ref={clienteSearchRef}
                  id="cliente"
                  type="text"
                  value={clienteSearch}
                  onChange={(e) => {
                    setClienteSearch(e.target.value)
                    setShowClienteList(true)
                  }}
                  onFocus={() => setShowClienteList(true)}
                  className="h-16 text-lg pl-10 border-2"
                  placeholder="Digite para buscar cliente..."
                  autoComplete="off"
                />
              </div>
              
              {showClienteList && filteredClientes.length > 0 && (
                <div className="mt-2 max-h-48 overflow-y-auto border-2 rounded-lg bg-white">
                  {filteredClientes.slice(0, 5).map((cliente) => (
                    <button
                      key={cliente.id}
                      type="button"
                      className="w-full p-4 text-left hover:bg-blue-50 border-b last:border-b-0 text-lg active:bg-blue-100"
                      onClick={() => handleClienteSelect(cliente)}
                    >
                      <div className="font-semibold">{cliente.nome}</div>
                      <div className="text-sm text-gray-500 capitalize">{cliente.tipo}</div>
                    </button>
                  ))}
                </div>
              )}
            </>
          ) : (
            <div className="flex items-center justify-between p-4 bg-green-50 border-2 border-green-300 rounded-lg">
              <div>
                <div className="font-semibold text-lg">{selectedCliente.nome}</div>
                <div className="text-sm text-gray-600 capitalize">{selectedCliente.tipo}</div>
              </div>
              <Button
                type="button"
                variant="ghost"
                size="sm"
                className="h-10"
                onClick={() => {
                  setSelectedCliente(null)
                  setClienteSearch("")
                  clienteSearchRef.current?.focus()
                }}
              >
                <X className="h-4 w-4" />
              </Button>
            </div>
          )}
        </Card>

        {/* Carga - Busca Rápida */}
        <Card className="p-4 bg-white shadow-md">
          <Label htmlFor="carga" className="text-lg font-semibold mb-2 block flex items-center gap-2">
            <Package className="h-5 w-5 text-blue-600" />
            Carga *
          </Label>
          {!selectedCarga ? (
            <>
              <div className="relative">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-5 w-5 text-gray-400" />
                <Input
                  ref={cargaSearchRef}
                  id="carga"
                  type="text"
                  value={cargaSearch}
                  onChange={(e) => {
                    setCargaSearch(e.target.value)
                    setShowCargaList(true)
                  }}
                  onFocus={() => setShowCargaList(true)}
                  className="h-16 text-lg pl-10 border-2"
                  placeholder="Digite fornecedor ou tipo..."
                  autoComplete="off"
                />
              </div>
              
              {showCargaList && filteredCargas.length > 0 && (
                <div className="mt-2 max-h-48 overflow-y-auto border-2 rounded-lg bg-white">
                  {filteredCargas.slice(0, 5).map((carga) => (
                    <button
                      key={carga.id}
                      type="button"
                      className="w-full p-4 text-left hover:bg-blue-50 border-b last:border-b-0 text-lg active:bg-blue-100"
                      onClick={() => handleCargaSelect(carga)}
                    >
                      <div className="font-semibold">{carga.fornecedor}</div>
                      <div className="text-sm text-gray-500 capitalize">
                        {carga.tipo_banana} - {carga.quantidade_caixas} caixas
                      </div>
                    </button>
                  ))}
                </div>
              )}
            </>
          ) : (
            <div className="flex items-center justify-between p-4 bg-green-50 border-2 border-green-300 rounded-lg">
              <div>
                <div className="font-semibold text-lg">{selectedCarga.fornecedor}</div>
                <div className="text-sm text-gray-600 capitalize">
                  {selectedCarga.tipo_banana} - {selectedCarga.quantidade_caixas} caixas
                </div>
              </div>
              <Button
                type="button"
                variant="ghost"
                size="sm"
                className="h-10"
                onClick={() => {
                  setSelectedCarga(null)
                  setCargaSearch("")
                  cargaSearchRef.current?.focus()
                }}
              >
                <X className="h-4 w-4" />
              </Button>
            </div>
          )}
        </Card>

        {/* Quantidade e Peso - Lado a Lado */}
        <div className="grid grid-cols-2 gap-4">
          {/* Quantidade de Caixas */}
          <Card className="p-4 bg-white shadow-md">
            <Label htmlFor="quantidade" className="text-base font-semibold mb-2 block">
              Qtd Caixas *
            </Label>
            <Input
              ref={quantidadeRef}
              id="quantidade"
              type="number"
              min="1"
              value={form.quantidade_caixas}
              onChange={(e) => setForm({ ...form, quantidade_caixas: e.target.value })}
              className="h-16 text-2xl text-center font-bold border-2"
              placeholder="0"
              required
            />
          </Card>

          {/* Peso Total */}
          <Card className="p-4 bg-white shadow-md">
            <Label htmlFor="peso" className="text-base font-semibold mb-2 block flex items-center gap-1">
              <Scale className="h-4 w-4" />
              Peso (kg) *
            </Label>
            <Input
              ref={pesoRef}
              id="peso"
              type="number"
              step="0.01"
              min="0"
              value={form.peso_total}
              onChange={(e) => setForm({ ...form, peso_total: e.target.value })}
              className="h-16 text-2xl text-center font-bold border-2"
              placeholder="0.00"
              required
            />
          </Card>
        </div>

        {/* Destino (Opcional) - Compacto */}
        {form.cliente_id && form.carga_id && (
          <Card className="p-4 bg-white shadow-md">
            <Label htmlFor="destino" className="text-base font-semibold mb-2 block flex items-center gap-1">
              <MapPin className="h-4 w-4 text-gray-500" />
              Destino (Opcional)
            </Label>
            <Input
              id="destino"
              type="text"
              value={form.destino}
              onChange={(e) => setForm({ ...form, destino: e.target.value })}
              className="h-14 text-lg border-2"
              placeholder="Ex: Rota Norte"
            />
          </Card>
        )}

        {/* Botão Salvar - Grande e Destaque */}
        <div className="pt-2">
          <Button
            type="submit"
            className="w-full h-20 bg-green-600 hover:bg-green-700 text-white text-xl font-bold rounded-lg shadow-lg active:scale-95 transition-transform"
            disabled={createPesagem.isPending || !form.cliente_id || !form.carga_id || !form.quantidade_caixas || !form.peso_total}
          >
            {createPesagem.isPending ? (
              <span>Salvando...</span>
            ) : (
              <>
                <Save className="h-6 w-6 mr-2" />
                Salvar Pesagem
              </>
            )}
          </Button>
          
          {/* Botão Limpar - Compacto */}
          <Button
            type="button"
            variant="ghost"
            className="w-full h-12 text-base mt-2 text-gray-600"
            onClick={resetForm}
          >
            Limpar Formulário
          </Button>
        </div>
      </form>
    </div>
  )
}
