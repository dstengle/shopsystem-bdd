import Link from '@mui/material/Link'
import { useContext, type MouseEvent, type ReactNode } from 'react'
import { pageAddress } from './artifactData.ts'
import { OpenBeside } from './beside.ts'

interface ThingLinkProps {
  /** the artifact name its page opens by; null for a thing with no page here */
  opens: string | null
  /** the thing's name, a link where it is an address of its own, as a report's */
  name?: string
  children: ReactNode
}

/** A link for a thing of the shop, which opens it beside the page where the page has a panel; else what it says alone. */
export function ThingLink({ opens, name = '', children }: ThingLinkProps) {
  const open = useContext(OpenBeside)
  if (opens === null) return name.startsWith('https://') ? <Link href={name}>{children}</Link> : <span>{children}</span>
  const choose = (event: MouseEvent) => {
    // a click for a new tab or window stays the browser's
    if (!open || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return
    event.preventDefault()
    open(opens)
  }
  return (
    <Link href={pageAddress(opens)} onClick={choose}>
      {children}
    </Link>
  )
}
