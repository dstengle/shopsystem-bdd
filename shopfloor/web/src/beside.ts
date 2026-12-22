import { createContext, useCallback, useEffect, useState } from 'react'

const KEPT = 'beside'

/** Opens the thing of an artifact name beside the page; null on a page that has no panel, whose links lead away. */
export const OpenBeside = createContext<((name: string) => void) | null>(null)

const shown = () => new URLSearchParams(window.location.search).get(KEPT) || null

/** What the panel shows, kept in the page's address, so that the back button and a copied link give it again. */
export function useBeside() {
  const [beside, setBeside] = useState(shown)
  useEffect(() => {
    const follow = () => setBeside(shown())
    window.addEventListener('popstate', follow)
    return () => window.removeEventListener('popstate', follow)
  }, [])
  const show = useCallback((name: string | null) => {
    if (name === shown()) return
    const query = name === null ? '' : `?${KEPT}=${encodeURIComponent(name)}`
    window.history.pushState(null, '', window.location.pathname + query)
    setBeside(name)
  }, [])
  return { beside, show }
}
