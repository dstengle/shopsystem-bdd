import CssBaseline from '@mui/material/CssBaseline'
import { ThemeProvider } from '@mui/material/styles'
import { ArtifactPage } from './ArtifactPage.tsx'
import { theme } from './theme.ts'
import { WorkPage } from './WorkPage.tsx'

/** The page the address is of: an artifact's, by its name, or the work page. */
export function App() {
  const name = decodeURIComponent(window.location.pathname.slice(1))
  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      {name ? <ArtifactPage name={name} /> : <WorkPage />}
    </ThemeProvider>
  )
}
