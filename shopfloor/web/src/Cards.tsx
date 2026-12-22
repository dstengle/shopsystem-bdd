import Button from '@mui/material/Button'
import Stack from '@mui/material/Stack'
import Typography from '@mui/material/Typography'
import { Children, useState, type ReactNode } from 'react'

interface CardsProps {
  /** what is said where there is no card */
  none: string
  /** how many cards are shown before the rest are folded */
  unfolded?: number
  children: ReactNode
}

/** A list of cards, those past the first `unfolded` folded under a button; or, with none, the words `none`. */
export function Cards({ none, unfolded = 30, children }: CardsProps) {
  const [open, setOpen] = useState(false)
  const cards = Children.toArray(children)
  if (cards.length === 0) return <Typography color="textSecondary">{none}</Typography>
  return (
    <>
      <Stack component="ul" spacing={1} sx={{ listStyle: 'none', m: 0, p: 0 }}>
        {open ? cards : cards.slice(0, unfolded)}
      </Stack>
      {cards.length > unfolded && (
        <Button aria-expanded={open} onClick={() => setOpen(!open)}>
          {open ? 'Show fewer' : `${cards.length - unfolded} more`}
        </Button>
      )}
    </>
  )
}
