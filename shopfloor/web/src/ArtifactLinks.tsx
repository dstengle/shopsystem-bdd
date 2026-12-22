import ChevronRightIcon from '@mui/icons-material/ChevronRight'
import Box from '@mui/material/Box'
import Paper from '@mui/material/Paper'
import Stack from '@mui/material/Stack'
import Typography from '@mui/material/Typography'
import { useId, type ReactNode } from 'react'
import type { ArtifactData, Connection } from './artifactData.ts'
import { Cards } from './Cards.tsx'
import { Folded } from './Folded.tsx'
import { ItemCard } from './ItemCard.tsx'
import { ThingLink } from './ThingLink.tsx'
import { called, grouped, summed, type Group } from './words.ts'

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

/** A step of the chain, a box, with the arrow to the next one; the last is the artifact itself, which stands out. */
function Step({ last = false, down, children }: { last?: boolean; down: boolean; children: ReactNode }) {
  const across = down ? 'column' : 'row'
  return (
    <Box
      component="li"
      sx={{
        display: 'flex',
        flexDirection: { xs: 'column', md: across },
        alignItems: 'stretch',
        gap: 0.5,
        flex: { md: down ? 'none' : '1 1 160px' },
        minWidth: 0,
      }}
    >
      <Paper
        variant="outlined"
        aria-current={last || undefined}
        sx={{ flex: 1, minWidth: 0, p: 1.25, overflowWrap: 'anywhere', ...(last && { borderColor: 'primary.main', borderWidth: 2 }) }}
      >
        {children}
      </Paper>
      {!last && (
        <ChevronRightIcon
          sx={{ alignSelf: 'center', color: 'text.secondary', transform: { xs: 'rotate(90deg)', md: down ? 'rotate(90deg)' : 'none' } }}
        />
      )}
    </Box>
  )
}

/** The chain drawn as steps, side by side where there is room, else and where `down` one below the other. */
function Chain({ data, down }: { data: ArtifactData; down: boolean }) {
  return (
    <Box component="nav" aria-label="Where it came from">
      <Box
        component="ol"
        sx={{
          display: 'flex',
          flexDirection: { xs: 'column', md: down ? 'column' : 'row' },
          flexWrap: { md: down ? 'nowrap' : 'wrap' },
          gap: 0.5,
          m: 0,
          p: 0,
          listStyle: 'none',
        }}
      >
        {data.origins.toReversed().map(({ name, kind, title, opens }) => (
          <Step key={name} down={down}>
            <Typography variant="body2" color="textSecondary">
              {kind}{' '}
              <ThingLink opens={opens} name={name}>
                {name}
              </ThingLink>
            </Typography>
            {title !== name && <Typography variant="body2">{` ${title}`}</Typography>}
          </Step>
        ))}
        <Step last down={down}>
          <Typography variant="body2">this {data.kind}</Typography>
        </Step>
      </Box>
    </Box>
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
        <Chain data={data} down={under === 1} />
      )}
    </Part>
  )
}

/** The card of a connected thing; a batch's says its items, for its name says nothing of what it built, and an item's that
 * waits on the person its questions. */
function Thing({ thing }: { thing: Connection }) {
  return (
    <ItemCard {...called(thing)} status={thing.status} opens={thing.opens}>
      {thing.items.map(({ name, title }) => (
        <Typography key={name} variant="body2" sx={{ overflowWrap: 'anywhere' }}>
          {title === null ? name : `${name} ${title}`}
        </Typography>
      ))}
      {thing.questions.length > 0 && (
        <Box component="ul" aria-label={`Questions of ${thing.name}`} sx={{ m: 0, mt: 0.5, pl: 2.5 }}>
          {thing.questions.map((question) => (
            <Typography key={question} component="li" variant="body2" sx={{ overflowWrap: 'anywhere' }}>
              {question}
            </Typography>
          ))}
        </Box>
      )}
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
  const sum = summed(data)
  return (
    <Part heading="Connected to" under={under}>
      {sum && <Typography>{sum}</Typography>}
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
