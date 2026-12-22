import Box from '@mui/material/Box'
import Breadcrumbs from '@mui/material/Breadcrumbs'
import Stack from '@mui/material/Stack'
import Typography from '@mui/material/Typography'
import { useId, type ReactNode } from 'react'
import type { ArtifactData, Connection } from './artifactData.ts'
import { Cards } from './Cards.tsx'
import { Folded } from './Folded.tsx'
import { ItemCard } from './ItemCard.tsx'
import { ThingLink } from './ThingLink.tsx'
import { called, grouped, type Group } from './words.ts'

const UNFOLDED = 6
const LEVELS = ['h2', 'h3', 'h4', 'h5'] as const

interface LinksProps {
  data: ArtifactData
  /** how many levels its headings stand below those of a page */
  under: 0 | 1
}

interface PartProps {
  heading: string
  under: 0 | 1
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
export function Origins({ data, under }: LinksProps) {
  if (data.origins.length === 0 && data.kind !== 'item') return null
  return (
    <Part heading="Where it came from" under={under}>
      {data.origins.length === 0 ? (
        <Typography color="textSecondary">Where it came from is not known.</Typography>
      ) : (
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
      )}
    </Part>
  )
}

/** The card of a connected thing; a batch's says its items, for its name says nothing of what it built. */
function Thing({ thing }: { thing: Connection }) {
  return (
    <ItemCard {...called(thing)} status={thing.status} opens={thing.opens}>
      {thing.items.map(({ name, title }) => (
        <Typography key={name} variant="body2" sx={{ overflowWrap: 'anywhere' }}>
          {title === null ? name : `${name} ${title}`}
        </Typography>
      ))}
    </ItemCard>
  )
}

/** Connections under a heading for each kind, side by side where there is room. */
function Groups({ groups, level }: { groups: Group[]; level: (typeof LEVELS)[number] }) {
  return (
    <Box
      sx={{
        display: 'grid',
        gap: 2,
        alignItems: 'start',
        gridTemplateColumns: 'repeat(auto-fill, minmax(min(100%, 240px), 1fr))',
      }}
    >
      {groups.map(({ heading, things }) => (
        <Stack key={heading} spacing={1} sx={{ minWidth: 0 }}>
          <Typography component={level} variant="h3">
            {things.length > 1 ? `${heading} (${things.length})` : heading}
          </Typography>
          <Cards none="" unfolded={UNFOLDED}>
            {things.map((thing) => (
              <Thing key={thing.name} thing={thing} />
            ))}
          </Cards>
        </Stack>
      ))}
    </Box>
  )
}

/** What an artifact is connected to by kind, what says less of it behind `More connections`, closed at first. */
export function Connections({ data, under }: LinksProps) {
  const { first, more } = grouped(data)
  return (
    <Part heading="Connected to" under={under}>
      {data.connections.length === 0 && <Typography color="textSecondary">It is connected to nothing.</Typography>}
      {first.length > 0 && <Groups groups={first} level={LEVELS[under + 1]} />}
      {more.length > 0 && (
        <Folded
          heading="More connections"
          count={more.reduce((sum, { things }) => sum + things.length, 0)}
          level={under ? 'h4' : 'h3'}
        >
          <Groups groups={more} level={LEVELS[under + 2]} />
        </Folded>
      )}
    </Part>
  )
}
