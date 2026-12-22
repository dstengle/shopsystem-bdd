import Chip from '@mui/material/Chip'

/** What a status of prioritized work means to the person, by its colour in the theme. */
function meaning(status: string) {
  if (status === 'ready') return 'ready'
  return status === 'needs-input' ? 'needsPerson' : 'waiting'
}

interface StatusChipProps {
  status: string
  /** whether the chip has the colour of what the status means to the person */
  byMeaning?: boolean
}

/** The status of an item or a batch, always its word; one that waits on the person stands out. */
export function StatusChip({ status, byMeaning = false }: StatusChipProps) {
  const plain = status === 'needs-input' ? 'warning' : 'primary'
  return (
    <Chip
      component="span"
      label={status}
      size="small"
      variant={byMeaning ? 'filled' : 'outlined'}
      color={byMeaning ? meaning(status) : plain}
    />
  )
}
