import { useEffect, useState } from 'react'
import type { WorkPageData } from './workPageData.ts'

const ADDRESS = '/work.json'
const LISTS = ['prioritized', 'upcoming', 'building', 'completed', 'merged']

export type Reading = { state: 'loading' } | { state: 'read'; data: WorkPageData } | { state: 'not read' }

function isWorkPageData(answer: unknown): answer is WorkPageData {
  if (typeof answer !== 'object' || answer === null) return false
  const held = answer as Record<string, unknown>
  return typeof held.shop === 'string' && LISTS.every((list) => Array.isArray(held[list]))
}

async function read(signal: AbortSignal): Promise<Reading> {
  try {
    const response = await fetch(ADDRESS, { signal })
    const answer: unknown = response.ok ? await response.json() : null
    return isWorkPageData(answer) ? { state: 'read', data: answer } : { state: 'not read' }
  } catch {
    return { state: 'not read' }
  }
}

/** The data of the work page, asked of the shop's server when the page opens and each time `again` is called. */
export function useWorkPageData(): { reading: Reading; again: () => void } {
  const [reading, setReading] = useState<Reading>({ state: 'loading' })
  const [asked, setAsked] = useState(0)
  useEffect(() => {
    const asking = new AbortController()
    void read(asking.signal).then((found) => {
      if (!asking.signal.aborted) setReading(found)
    })
    return () => asking.abort()
  }, [asked])
  const again = () => {
    setReading({ state: 'loading' })
    setAsked((times) => times + 1)
  }
  return { reading, again }
}
