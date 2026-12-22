import ExpandMoreIcon from '@mui/icons-material/ExpandMore'
import Accordion from '@mui/material/Accordion'
import AccordionDetails from '@mui/material/AccordionDetails'
import AccordionSummary from '@mui/material/AccordionSummary'
import Typography from '@mui/material/Typography'
import { useId, type ReactNode } from 'react'

interface FoldedProps {
  heading: string
  /** how many things it holds, said in its heading */
  count: number
  /** the level of its heading among those of the page */
  level: 'h2' | 'h3' | 'h4'
  children: ReactNode
}

/** A part of a page closed at first, its heading, which opens it, with the count of what it holds. */
export function Folded({ heading, count, level, children }: FoldedProps) {
  const id = useId()
  return (
    <Accordion variant="outlined" disableGutters slotProps={{ heading: { component: level } }}>
      <AccordionSummary id={id} aria-controls={`${id}-held`} expandIcon={<ExpandMoreIcon />}>
        <Typography component="span" variant="h3">
          {`${heading} (${count})`}
        </Typography>
      </AccordionSummary>
      <AccordionDetails>{children}</AccordionDetails>
    </Accordion>
  )
}
