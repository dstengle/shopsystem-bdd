import Alert from '@mui/material/Alert'
import Button from '@mui/material/Button'

/** What is said in place of `what`, whose data the server did not give, with a button that asks for it again. */
export function NotRead({ what, again }: { what: string; again: () => void }) {
  return (
    <Alert severity="error" action={<Button color="inherit" onClick={again}>Try again</Button>}>
      {`${what} not read: the shop gave no data for this page. Is its server, shop work open, still running?`}
    </Alert>
  )
}
