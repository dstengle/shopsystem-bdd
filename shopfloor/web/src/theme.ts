import { createTheme, type SimplePaletteColorOptions } from '@mui/material/styles'

/** What a status of prioritized work means to the person, each a colour of the theme: the ground and its text. */
interface MeaningColours {
  waiting: SimplePaletteColorOptions
  ready: SimplePaletteColorOptions
  needsPerson: SimplePaletteColorOptions
}

declare module '@mui/material/styles' {
  interface Palette extends MeaningColours {}
  interface PaletteOptions extends MeaningColours {}
}

declare module '@mui/material/Chip' {
  interface ChipPropsColorOverrides extends Record<keyof MeaningColours, true> {}
}

/**
 * The look of the shop's pages, the one place that states a colour. Its light colours, type and corners are those of
 * plugin/scripts/spec_page_style.py; the dark ones are the same hues on a dark ground. The browser's setting picks
 * light or dark. The colours of `MeaningColours` are on trial: they are changed here alone.
 */
export const theme = createTheme({
  cssVariables: true,
  colorSchemes: {
    light: {
      palette: {
        primary: { main: '#2f56d0', dark: '#1d4ed8', contrastText: '#ffffff' },
        success: { main: '#2c8a4b' },
        info: { main: '#4f74e8' },
        warning: { light: '#fdecc8', main: '#5c3c00' },
        waiting: { main: '#dfe2ea', contrastText: '#424a5c' },
        ready: { main: '#cdeed8', contrastText: '#17502b' },
        needsPerson: { main: '#fdecc8', contrastText: '#5c3c00' },
        background: { default: '#f4f5f8', paper: '#ffffff' },
        text: { primary: '#151a26', secondary: '#4a5264' },
        divider: '#dfe2ea',
      },
    },
    dark: {
      palette: {
        primary: { main: '#9db4f7', dark: '#7d9af2', contrastText: '#10224f' },
        success: { main: '#6cc48a' },
        info: { main: '#8ba4f3' },
        warning: { main: '#fdecc8', dark: '#5c3c00' },
        waiting: { main: '#424a5c', contrastText: '#f4f5f8' },
        ready: { main: '#1f5a35', contrastText: '#cdeed8' },
        needsPerson: { main: '#5c3c00', contrastText: '#fdecc8' },
        background: { default: '#151a26', paper: '#1e2534' },
        text: { primary: '#f4f5f8', secondary: '#b7bdcb' },
        divider: '#424a5c',
      },
    },
  },
  shape: { borderRadius: 8 },
  components: { MuiCard: { styleOverrides: { root: { borderRadius: 12 } } } },
  typography: {
    fontFamily: 'Inter, system-ui, sans-serif',
    body1: { fontSize: 15, lineHeight: 1.55 },
    body2: { fontSize: 14, lineHeight: 1.55 },
    h1: { fontSize: 26, fontWeight: 700, lineHeight: 1.2, letterSpacing: '-0.01em' },
    h2: { fontSize: 21, fontWeight: 700, lineHeight: 1.3 },
    h3: { fontSize: 16, fontWeight: 600, lineHeight: 1.4 },
    button: { fontWeight: 600, textTransform: 'none' },
  },
})
