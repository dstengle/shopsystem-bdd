import Box from '@mui/material/Box'
import Button from '@mui/material/Button'
import Card from '@mui/material/Card'
import CardContent from '@mui/material/CardContent'
import Link from '@mui/material/Link'
import Skeleton from '@mui/material/Skeleton'
import Stack from '@mui/material/Stack'
import Typography from '@mui/material/Typography'
import { Children, useId, useState, type ReactNode } from 'react'
import { ItemCard } from './ItemCard.tsx'
import { StatusChip } from './StatusChip.tsx'
import type { BatchBeingBuilt, MergedBatch, StartedEpic, WorkPageData } from './workPageData.ts'

const FOLDED = 30

interface ColumnProps {
  heading: string
  /** whether it comes first where the columns stand one under another */
  firstWhenStacked?: boolean
  children: ReactNode
}

/** A column of the page, a region named by its heading. */
function Column({ heading, firstWhenStacked = false, children }: ColumnProps) {
  const id = useId()
  const order = firstWhenStacked ? { xs: -1, lg: 0 } : undefined
  return (
    <Stack component="section" aria-labelledby={id} spacing={1.5} sx={{ minWidth: 0, order }}>
      <Typography id={id} variant="h2">
        {heading}
      </Typography>
      {children}
    </Stack>
  )
}

/** A list of cards, those past the first `FOLDED` folded under a button; or, with none, the words `none`. */
function Cards({ none, children }: { none: string; children: ReactNode }) {
  const [open, setOpen] = useState(false)
  const cards = Children.toArray(children)
  if (cards.length === 0) return <Typography color="textSecondary">{none}</Typography>
  return (
    <>
      <Stack component="ul" spacing={1} sx={{ listStyle: 'none', m: 0, p: 0 }}>
        {open ? cards : cards.slice(0, FOLDED)}
      </Stack>
      {cards.length > FOLDED && (
        <Button aria-expanded={open} onClick={() => setOpen(!open)}>
          {open ? 'Show fewer' : `${cards.length - FOLDED} more`}
        </Button>
      )}
    </>
  )
}

function NameAndTitle({ name, title }: { name: string; title: string }) {
  return (
    <>
      <Link href={`/${name}`}>{name}</Link>
      {title !== name && ` ${title}`}
    </>
  )
}

/** A started epic over its items still to deliver, by name alone: an epic may hold many. */
function Epic({ epic }: { epic: StartedEpic }) {
  const left = epic.to_deliver
  return (
    <Card variant="outlined">
      <CardContent component={Stack} spacing={1}>
        <Typography variant="h3">
          <NameAndTitle name={epic.epic} title={epic.title} />
        </Typography>
        <Typography variant="body2" color="textSecondary">
          {`Still to deliver: ${left.length} item${left.length === 1 ? '' : 's'}`}
        </Typography>
        {left.length > 0 && (
          <Stack
            component="ul"
            direction="row"
            sx={{ flexWrap: 'wrap', columnGap: 1.5, rowGap: 0.5, listStyle: 'none', m: 0, p: 0 }}
          >
            {left.map(({ name }) => (
              <li key={name}>
                <Link href={`/${name}`}>{name}</Link>
              </li>
            ))}
          </Stack>
        )}
      </CardContent>
    </Card>
  )
}

function Batch({ batch }: { batch: BatchBeingBuilt }) {
  return (
    <Card variant="outlined">
      <CardContent component={Stack} spacing={1.5}>
        <Typography variant="h3">
          <NameAndTitle name={batch.name} title={batch.title} />{' '}
          {batch.status && <StatusChip status={batch.status} />}
        </Typography>
        <Cards none="It holds no item.">
          {batch.items.map((item) => (
            <ItemCard key={item.name} {...item} />
          ))}
        </Cards>
      </CardContent>
    </Card>
  )
}

function Merged({ batch }: { batch: MergedBatch }) {
  return (
    <Card component="li" variant="outlined">
      <CardContent sx={{ p: 1.5, '&:last-child': { pb: 1.5 } }}>
        <NameAndTitle name={batch.name} title={batch.title} />
        {batch.merge_date && (
          <Typography variant="body2" color="textSecondary">
            merged on {batch.merge_date}
          </Typography>
        )}
      </CardContent>
    </Card>
  )
}

function Waiting() {
  return <Skeleton variant="rounded" height={160} />
}

/**
 * The three columns of the work page (decision 0224), side by side where there is room, else one under another with
 * what is being built first (decision 0234); `data` null while it loads.
 */
export function WorkColumns({ data }: { data: WorkPageData | null }) {
  return (
    <Box
      sx={{
        display: 'grid',
        gap: 3,
        alignItems: 'start',
        gridTemplateColumns: { xs: 'minmax(0, 1fr)', lg: 'repeat(3, minmax(0, 1fr))' },
      }}
    >
      <Column heading="Prioritized work">
        {data ? (
          <>
            <Cards none="No item is ready or shaped.">
              {data.prioritized.map(({ name, title, status }) => (
                <ItemCard key={name} name={name} title={title} status={status} byMeaning />
              ))}
            </Cards>
            <Typography variant="h2">Up next</Typography>
            {data.upcoming.length === 0 && (
              <Typography color="textSecondary">No started epic holds an item.</Typography>
            )}
            {data.upcoming.map((epic) => (
              <Epic key={epic.epic} epic={epic} />
            ))}
          </>
        ) : (
          <Waiting />
        )}
      </Column>
      <Column heading="Being built" firstWhenStacked>
        {!data && <Waiting />}
        {data?.building.length === 0 && (
          <Typography color="textSecondary">There is no batch being built.</Typography>
        )}
        {data?.building.map((batch) => (
          <Batch key={batch.name} batch={batch} />
        ))}
      </Column>
      <Column heading="Work completed">
        {data ? (
          <>
            <Cards none="No item is delivered by a merged batch yet.">
              {data.completed.map((item) => (
                <ItemCard key={item.name} name={item.name} title={item.title}>
                  <Typography variant="body2" color="textSecondary">
                    by <Link href={`/${item.batch}`}>{item.batch}</Link>
                    {item.merge_date && ` merged on ${item.merge_date}`}
                  </Typography>
                </ItemCard>
              ))}
            </Cards>
            <Typography variant="h2">Merged last</Typography>
            <Cards none="No batch is merged yet.">
              {data.merged.map((batch) => (
                <Merged key={batch.name} batch={batch} />
              ))}
            </Cards>
          </>
        ) : (
          <Waiting />
        )}
      </Column>
    </Box>
  )
}
