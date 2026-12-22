import Box from '@mui/material/Box'
import Paper from '@mui/material/Paper'
import type { Theme } from '@mui/material/styles'
import useMediaQuery from '@mui/material/useMediaQuery'
import { useLayoutEffect } from 'react'
import { ArtifactParts } from './ArtifactParts.tsx'
import { dataAddress, isArtifactData } from './artifactData.ts'
import { BeingRead } from './BeingRead.tsx'
import { OpenBeside, useBeside } from './beside.ts'
import { BesidePanel } from './BesidePanel.tsx'
import { Frame } from './Frame.tsx'
import { NotRead } from './NotRead.tsx'
import { useData } from './useData.ts'
import { called } from './words.ts'

const PANEL_WIDTH = 440

/** The page of the artifact `name`, what is chosen on it opened in a panel beside it (decision 0236). */
export function ArtifactPage({ name }: { name: string }) {
  const { reading, again } = useData(dataAddress(name), isArtifactData)
  const { beside, show } = useBeside()
  const wide = useMediaQuery((theme: Theme) => theme.breakpoints.up('lg'), { noSsr: true })
  const data = reading.state === 'read' ? reading.data : null
  const shown = data && called({ ...data, name: data.opens })
  const title = shown ? `${shown.name}: ${shown.title}` : name
  useLayoutEffect(() => {
    document.title = title
  }, [title])
  return (
    <OpenBeside value={show}>
      <Box sx={{ mr: beside && wide ? `${PANEL_WIDTH}px` : 0 }}>
        <Frame shop={data?.shop}>
          <Box component="main" aria-busy={reading.state === 'loading'} sx={{ px: { xs: 2, sm: 3 }, pb: 6 }}>
            {reading.state === 'not read' ? (
              <NotRead what={name} again={again} />
            ) : (
              <Paper variant="outlined" sx={{ p: { xs: 2, sm: 3 }, maxWidth: 960 }}>
                {data ? <ArtifactParts data={data} /> : <BeingRead what={name} height={320} />}
              </Paper>
            )}
          </Box>
        </Frame>
      </Box>
      {beside && <BesidePanel name={beside} wide={wide} width={PANEL_WIDTH} close={() => show(null)} />}
    </OpenBeside>
  )
}
