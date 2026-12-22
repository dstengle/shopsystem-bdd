import Box from '@mui/material/Box'
import { useLayoutEffect } from 'react'
import { Frame } from './Frame.tsx'
import { NotRead } from './NotRead.tsx'
import { holds, useData } from './useData.ts'
import { WorkColumns } from './WorkColumns.tsx'
import type { WorkPageData } from './workPageData.ts'

const isWorkPageData = (answer: unknown): answer is WorkPageData =>
  holds(answer, ['shop'], ['prioritized', 'upcoming', 'building', 'completed', 'merged'])

/** The work page of the shop. */
export function WorkPage() {
  const { reading, again } = useData('/work.json', isWorkPageData)
  const data = reading.state === 'read' ? reading.data : null
  const heading = data ? `The work of ${data.shop}` : 'Work'
  useLayoutEffect(() => {     // the title changes with the page, never after it
    document.title = heading
  }, [heading])
  return (
    <Frame shop={data?.shop} heading={heading} here="/?work">
      <Box component="main" aria-busy={reading.state === 'loading'} sx={{ px: { xs: 2, sm: 3 }, pb: 6 }}>
        {reading.state === 'not read' ? <NotRead what="work" again={again} /> : <WorkColumns data={data} />}
      </Box>
    </Frame>
  )
}
