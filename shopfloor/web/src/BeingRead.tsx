import Skeleton from '@mui/material/Skeleton'
import Stack from '@mui/material/Stack'
import Typography from '@mui/material/Typography'

/** What is said in place of `what` while its data is read: the server reads the whole shop for its first page. */
export function BeingRead({ what, height }: { what: string; height: number }) {
  return (
    <Stack spacing={1.5}>
      <Typography component="output" color="textSecondary">
        {`Reading ${what} … The first page after the server starts takes longer, a few seconds in a large shop: every text of the shop is read for what it names.`}
      </Typography>
      <Skeleton variant="rounded" height={height} />
    </Stack>
  )
}
