"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { useAuthStore } from "@/store/auth.store"

/**
 * Layout Mobile Otimizado para Galpão
 * 
 * Características:
 * - Botões grandes (mínimo 56x56px para uso com luvas)
 * - Alto contraste
 * - Interface simples e direta
 * - Resistente a suor/umidade
 * - Fácil limpeza visual
 */
export default function MobileLayout({
  children,
}: {
  children: React.ReactNode
}) {
  const { isAuthenticated, checkAuth } = useAuthStore()
  const router = useRouter()
  const [isChecking, setIsChecking] = useState(true)

  // Verificar autenticação ao montar
  useEffect(() => {
    const verifyAuth = async () => {
      setIsChecking(true)
      await checkAuth()
      setIsChecking(false)
    }
    verifyAuth()
  }, [checkAuth])

  // Redirecionar apenas após verificação completa
  useEffect(() => {
    if (!isChecking && !isAuthenticated) {
      router.push("/login?redirect=/mobile/pesagem")
    }
  }, [isChecking, isAuthenticated, router])

  // Prevenir zoom em inputs (comum em mobile)
  useEffect(() => {
    const meta = document.createElement("meta")
    meta.name = "viewport"
    meta.content = "width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no"
    document.getElementsByTagName("head")[0].appendChild(meta)

    return () => {
      const viewport = document.querySelector('meta[name="viewport"]')
      if (viewport) viewport.remove()
    }
  }, [])

  // Mostrar loading enquanto verifica
  if (isChecking) {
    return (
      <div className="min-h-screen bg-gray-100 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Verificando autenticação...</p>
        </div>
      </div>
    )
  }

  // Se não está autenticado, o useEffect já redirecionou
  if (!isAuthenticated) {
    return null
  }

  return (
    <div className="min-h-screen bg-gray-100 safe-area-inset">
      <div className="max-w-md mx-auto bg-white min-h-screen shadow-lg">
        {children}
      </div>
    </div>
  )
}

