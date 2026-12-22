import { useEffect, useState } from 'react'

export type Reading<T> = { state: 'loading' } | { state: 'read'; data: T } | { state: 'not read' }

type IsData<T> = (answer: unknown) => answer is T

/** Whether `answer` is an object with a text for each of `texts` and a list for each of `lists`. */
export function holds(answer: unknown, texts: string[], lists: string[]) {
  if (typeof answer !== 'object' || answer === null) return false
  const held = answer as Record<string, unknown>
  return texts.every((name) => typeof held[name] === 'string') && lists.every((name) => Array.isArray(held[name]))
}

async function read<T>(address: string, isData: IsData<T>, signal: AbortSignal): Promise<Reading<T>> {
  try {
    const response = await fetch(address, { signal })
    const answer: unknown = response.ok ? await response.json() : null
    return isData(answer) ? { state: 'read', data: answer } : { state: 'not read' }
  } catch {
    return { state: 'not read' }
  }
}

/**
 * The data object at `address`, asked of the shop's server when the address is first given or changes and each time
 * `again` is called; `isData`, one function for as long as the page stands, says whether an answer is one.
 */
export function useData<T>(address: string, isData: IsData<T>): { reading: Reading<T>; again: () => void } {
  const [found, setFound] = useState<{ of: string; reading: Reading<T> }>({ of: address, reading: { state: 'loading' } })
  const [asked, setAsked] = useState(0)
  useEffect(() => {
    const asking = new AbortController()
    void read(address, isData, asking.signal).then((reading) => {
      if (!asking.signal.aborted) setFound({ of: address, reading })
    })
    return () => asking.abort()
  }, [address, isData, asked])
  const again = () => {
    setFound({ of: address, reading: { state: 'loading' } })
    setAsked((times) => times + 1)
  }
  return { reading: found.of === address ? found.reading : { state: 'loading' }, again }
}
