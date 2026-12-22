import Box from '@mui/material/Box'
import Typography from '@mui/material/Typography'
import { useMemo } from 'react'
import { dataAddress, isArtifactData, type Connection } from './artifactData.ts'
import { Words } from './Inlines.tsx'
import { questionsOf } from './markdown.ts'
import { useData } from './useData.ts'

/**
 * The questions of an item that waits on the person, what each names a link. A connection says its questions as words
 * alone, so what they name is read from the item's own data; until that is read, or where it is not, they are words.
 */
export function Questions({ thing: { name, opens, questions } }: { thing: Connection }) {
  const { reading } = useData(dataAddress(opens ?? name), isArtifactData)
  const item = reading.state === 'read' ? reading.data : null
  const asked = useMemo(() => questionsOf(questions, item), [questions, item])
  return (
    <Box component="ul" aria-label={`Questions of ${name}`} aria-busy={reading.state === 'loading'} sx={{ m: 0, mt: 0.5, pl: 2.5 }}>
      {asked.map((held, at) => (
        <Typography key={at} component="li" variant="body2" sx={{ overflowWrap: 'anywhere' }}>
          <Words held={held} />
        </Typography>
      ))}
    </Box>
  )
}
