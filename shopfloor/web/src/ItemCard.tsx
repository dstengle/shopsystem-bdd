import Box from '@mui/material/Box'
import Card from '@mui/material/Card'
import CardContent from '@mui/material/CardContent'
import Stack from '@mui/material/Stack'
import Typography from '@mui/material/Typography'
import type { ReactNode } from 'react'
import { StatusChip } from './StatusChip.tsx'
import { ThingLink } from './ThingLink.tsx'

interface ItemCardProps {
  name: string
  /** null where no item of the name can be read: its name is then no link */
  title: string | null
  status?: string | null
  /** the artifact name its page opens by, where that is not its name; null where it has no page */
  opens?: string | null
  /** whether the status has the colour of what it means to the person */
  byMeaning?: boolean
  /** what more the card says, under the title */
  children?: ReactNode
}

/** An item, or another thing of the shop, in a list of cards: its name, a link, its status and its whole title. */
export function ItemCard({ name, title, status, opens, byMeaning, children }: ItemCardProps) {
  const page = opens === undefined && title !== null ? name : (opens ?? null)
  return (
    <Card component="li" variant="outlined">
      <CardContent sx={{ p: 1.5, '&:last-child': { pb: 1.5 } }}>
        <Stack direction="row" spacing={1} sx={{ alignItems: 'center', justifyContent: 'space-between' }}>
          <Box sx={{ minWidth: 0, overflowWrap: 'anywhere' }}>
            <ThingLink opens={page} name={name}>
              {name}
            </ThingLink>
          </Box>
          {status && <StatusChip status={status} byMeaning={byMeaning} />}
        </Stack>
        {title !== name && (
          <Typography variant="body2" sx={{ overflowWrap: 'anywhere' }}>
            {title ?? 'no item of this name can be read'}
          </Typography>
        )}
        {children}
      </CardContent>
    </Card>
  )
}
