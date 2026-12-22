import Box from '@mui/material/Box'
import type { Inline } from './markdown.ts'
import { ThingLink } from './ThingLink.tsx'

/** The pieces of a line, each mention a link for what it names. */
export function Words({ held }: { held: Inline[] }) {
  return held.map((piece, at) => {
    if (piece.is === 'words') return piece.text
    if (piece.is === 'mention') {
      return (
        <ThingLink key={at} opens={piece.mention.opens}>
          {piece.mention.shown}
        </ThingLink>
      )
    }
    return piece.is === 'code' ? (
      <Box key={at} component="code" sx={{ bgcolor: 'action.hover', borderRadius: 0.5, px: 0.5, fontSize: '0.92em' }}>
        <Words held={piece.held} />
      </Box>
    ) : (
      <strong key={at}>
        <Words held={piece.held} />
      </strong>
    )
  })
}
