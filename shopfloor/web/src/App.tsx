import Container from '@mui/material/Container'
import CssBaseline from '@mui/material/CssBaseline'
import { ThemeProvider } from '@mui/material/styles'
import Typography from '@mui/material/Typography'
import { theme } from './theme.ts'

export function App() {
  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <Container component="main" sx={{ py: 3 }}>
        <Typography variant="h1">Shop</Typography>
      </Container>
    </ThemeProvider>
  )
}
