/**
 * Hook para suporte a código de barras (futuro)
 * 
 * Preparado para integração futura com:
 * - Scanner de código de barras físico
 * - Câmera do dispositivo
 * - Leitura de QR codes
 */
import { useState, useEffect, useCallback } from "react"

interface BarcodeScannerOptions {
  onScan?: (code: string) => void
  enabled?: boolean
}

export function useBarcodeScanner(options: BarcodeScannerOptions = {}) {
  const { onScan, enabled = false } = options
  const [isScanning, setIsScanning] = useState(false)
  const [lastScannedCode, setLastScannedCode] = useState<string | null>(null)

  // Handler para quando código é escaneado
  const handleScan = useCallback(
    (code: string) => {
      if (!enabled) return

      setLastScannedCode(code)
      setIsScanning(false)

      if (onScan) {
        onScan(code)
      }
    },
    [enabled, onScan]
  )

  // Simular escaneamento via teclado (para testes)
  useEffect(() => {
    if (!enabled) return

    const handleKeyPress = (e: KeyboardEvent) => {
      // Se pressionar 'S' + Ctrl, simula escaneamento
      if (e.key === "s" && (e.ctrlKey || e.metaKey)) {
        e.preventDefault()
        // Simular código de barras (formato: CLIENTE-123 ou CARGA-456)
        const mockCode = `TEST-${Date.now()}`
        handleScan(mockCode)
      }
    }

    window.addEventListener("keydown", handleKeyPress)
    return () => window.removeEventListener("keydown", handleKeyPress)
  }, [enabled, handleScan])

  return {
    isScanning,
    lastScannedCode,
    startScan: () => setIsScanning(true),
    stopScan: () => setIsScanning(false),
    clearLastCode: () => setLastScannedCode(null),
  }
}

/**
 * Função auxiliar para processar código de barras
 * 
 * Formato esperado:
 * - CLIENTE-{uuid} ou CLIENTE-{nome}
 * - CARGA-{uuid} ou CARGA-{fornecedor}
 */
export function parseBarcode(code: string): {
  type: "cliente" | "carga" | "unknown"
  identifier: string
} {
  const parts = code.split("-")
  
  if (parts.length < 2) {
    return { type: "unknown", identifier: code }
  }

  const prefix = parts[0].toUpperCase()
  const identifier = parts.slice(1).join("-")

  if (prefix === "CLIENTE" || prefix === "CLI") {
    return { type: "cliente", identifier }
  }

  if (prefix === "CARGA" || prefix === "CARG") {
    return { type: "carga", identifier }
  }

  return { type: "unknown", identifier: code }
}

