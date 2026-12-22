import Card from '@mui/material/Card'
import CardContent from '@mui/material/CardContent'
import Link from '@mui/material/Link'
import Stack from '@mui/material/Stack'
import Typography from '@mui/material/Typography'
import type { ReactNode } from 'react'
import { StatusChip } from './StatusChip.tsx'

interface ItemCardProps {
  name: string
  /** null where no item of the name can be read: its name is then no link */
  title: string | null
  status?: string | null
  /** whether the status has the colour of what it means to the person */
  byMeaning?: boolean
  /** what more the card says, under the title */
  children?: ReactNode
}

/** An item in a list of cards: its name, a link to its page, its status and its whole title. */
export function ItemCard({ name, title, status, byMeaning, children }: ItemCardProps) {
  return (
    <Card component="li" variant="outlined">
      <CardContent sx={{ p: 1.5, '&:last-child': { pb: 1.5 } }}>
        <Stack direction="row" spacing={1} sx={{ alignItems: 'center', justifyContent: 'space-between' }}>
          {title === null ? <span>{name}</span> : <Link href={`/${name}`}>{name}</Link>}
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
