import Chip from '@mui/material/Chip'

/** The status of an item or a batch; one that waits on the person stands out. */
export function StatusChip({ status }: { status: string }) {
  return (
    <Chip
      component="span"
      label={status}
      size="small"
      variant="outlined"
      color={status === 'needs-input' ? 'warning' : 'primary'}
    />
  )
}
