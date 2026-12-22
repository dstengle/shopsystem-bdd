import Box from '@mui/material/Box'
import Breadcrumbs from '@mui/material/Breadcrumbs'
import Stack from '@mui/material/Stack'
import Typography from '@mui/material/Typography'
import { useId, type ReactNode } from 'react'
import type { ArtifactData, Connection } from './artifactData.ts'
import { Cards } from './Cards.tsx'
import { ItemCard } from './ItemCard.tsx'
import { ThingLink } from './ThingLink.tsx'

const UNFOLDED = 6
const LEVELS = ['h2', 'h3', 'h4'] as const

interface PartProps {
  heading: string
  under: number
  children: ReactNode
}

/** A part of an artifact, a region named by its heading. */
function Part({ heading, under, children }: PartProps) {
  const id = useId()
  return (
    <Stack component="section" aria-labelledby={id} spacing={1}>
      <Typography id={id} component={LEVELS[under]} variant="h2">
        {heading}
      </Typography>
      {children}
    </Stack>
  )
}

/** Where an artifact came from: the chain from its first origin, the person's words where it leads to them, to it. */
export function Origins({ data, under }: { data: ArtifactData; under: number }) {
  if (data.origins.length === 0) return null
  return (
    <Part heading="Where it came from" under={under}>
      <Breadcrumbs separator="→" maxItems={20} aria-label="Where it came from">
        {data.origins.toReversed().map(({ name, kind, title, opens }) => (
          <Box key={name} component="span" sx={{ overflowWrap: 'anywhere' }}>
            {kind}{' '}
            <ThingLink opens={opens} name={name}>
              {name}
            </ThingLink>
            {title !== name && ` ${title}`}
          </Box>
        ))}
        <Typography component="span" color="textPrimary">
          this {data.kind}
        </Typography>
      </Breadcrumbs>
    </Part>
  )
}

function byKind(connections: Connection[]) {
  const kinds = new Map<string, Connection[]>()
  for (const each of connections) kinds.set(each.connection, [...(kinds.get(each.connection) ?? []), each])
  return [...kinds]
}

/** What an artifact is connected to, under a heading for each connection kind, side by side where there is room. */
export function Connections({ data, under }: { data: ArtifactData; under: number }) {
  return (
    <Part heading="Connected to" under={under}>
      {data.connections.length === 0 && <Typography color="textSecondary">It is connected to nothing.</Typography>}
      <Box
        sx={{
          display: 'grid',
          gap: 2,
          alignItems: 'start',
          gridTemplateColumns: 'repeat(auto-fill, minmax(min(100%, 240px), 1fr))',
        }}
      >
        {byKind(data.connections).map(([kind, things]) => (
          <Stack key={kind} spacing={1} sx={{ minWidth: 0 }}>
            <Typography component={LEVELS[under + 1]} variant="h3">
              {kind[0].toUpperCase() + kind.slice(1)}
            </Typography>
            <Cards none="" unfolded={UNFOLDED}>
              {things.map((thing) => (
                <ItemCard key={thing.name} name={thing.name} title={thing.title} status={thing.status} opens={thing.opens} />
              ))}
            </Cards>
          </Stack>
        ))}
      </Box>
    </Part>
  )
}
