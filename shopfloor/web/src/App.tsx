import Alert from '@mui/material/Alert'
import Box from '@mui/material/Box'
import Button from '@mui/material/Button'
import CssBaseline from '@mui/material/CssBaseline'
import { ThemeProvider } from '@mui/material/styles'
import { useLayoutEffect } from 'react'
import { Frame } from './Frame.tsx'
import { theme } from './theme.ts'
import { useWorkPageData } from './useWorkPageData.ts'
import { WorkColumns } from './WorkColumns.tsx'

/** The work page of the shop. */
export function App() {
  const { reading, again } = useWorkPageData()
  const data = reading.state === 'read' ? reading.data : null
  const heading = data ? `The work of ${data.shop}` : 'Work'
  useLayoutEffect(() => {     // the title changes with the page, never after it
    document.title = heading
  }, [heading])
  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <Frame shop={data?.shop ?? 'This shop'} heading={heading}>
        <Box component="main" aria-busy={reading.state === 'loading'} sx={{ px: { xs: 2, sm: 3 }, pb: 6 }}>
          {reading.state === 'not read' ? (
            <Alert severity="error" action={<Button color="inherit" onClick={again}>Try again</Button>}>
              work not read: the shop gave no data for this page. Is its server, shop work open, still running?
            </Alert>
          ) : (
            <WorkColumns data={data} />
          )}
        </Box>
      </Frame>
    </ThemeProvider>
  )
}
