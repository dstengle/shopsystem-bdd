import Divider from '@mui/material/Divider'
import Stack from '@mui/material/Stack'
import { ArtifactHeader } from './ArtifactHeader.tsx'
import type { ArtifactData } from './artifactData.ts'
import { Connections, Origins } from './ArtifactLinks.tsx'
import { ArtifactText } from './ArtifactText.tsx'

interface ArtifactPartsProps {
  data: ArtifactData
  /** whether they stand in the panel, whose headings are below the page's */
  inPanel?: boolean
}

/** The parts of an artifact of any kind, in their order (decision 0236): header, origins, connections, text. */
export function ArtifactParts({ data, inPanel = false }: ArtifactPartsProps) {
  const under = inPanel ? 1 : 0
  return (
    <Stack spacing={3}>
      <ArtifactHeader data={data} level={inPanel ? 'h2' : 'h1'} />
      <Origins data={data} under={under} />
      <Connections data={data} under={under} />
      <Divider />
      <ArtifactText data={data} under={under} />
    </Stack>
  )
}
