import MenuIcon from '@mui/icons-material/Menu'
import AppBar from '@mui/material/AppBar'
import Box from '@mui/material/Box'
import Button from '@mui/material/Button'
import Drawer from '@mui/material/Drawer'
import IconButton from '@mui/material/IconButton'
import TextField from '@mui/material/TextField'
import Toolbar from '@mui/material/Toolbar'
import Typography from '@mui/material/Typography'
import { useState, type ReactNode } from 'react'
import { Menu } from './Menu.tsx'

const MENU_WIDTH = 232

/** The search of the pages Python writes, answered by them. */
function Search() {
  return (
    <Box component="search" sx={{ flex: '0 1 360px' }}>
      <Box component="form" action="/" method="get" sx={{ display: 'flex', gap: 1 }}>
        <TextField
          type="search"
          name="search"
          size="small"
          fullWidth
          placeholder="Words, or a name such as i12"
          slotProps={{ htmlInput: { 'aria-label': 'Search the shop' } }}
        />
        <Button type="submit" variant="contained" disableElevation>
          Search
        </Button>
      </Box>
    </Box>
  )
}

interface FrameProps {
  shop: string
  heading: string
  children: ReactNode
}

/** What stands around a page: the menu, beside it where there is room and else opened by a button, its heading and the search. */
export function Frame({ shop, heading, children }: FrameProps) {
  const [open, setOpen] = useState(false)
  const paper = { sx: { width: MENU_WIDTH, boxSizing: 'border-box' } }
  return (
    <Box sx={{ display: 'flex', minHeight: '100vh' }}>
      <Drawer
        variant="permanent"
        slotProps={{ paper }}
        sx={{ display: { xs: 'none', md: 'block' }, width: MENU_WIDTH, flexShrink: 0 }}
      >
        <Menu shop={shop} />
      </Drawer>
      <Drawer open={open} onClose={() => setOpen(false)} slotProps={{ paper }} sx={{ display: { md: 'none' } }}>
        <Menu shop={shop} />
      </Drawer>
      <Box sx={{ flex: 1, minWidth: 0 }}>
        <AppBar position="static" color="transparent" elevation={0}>
          <Toolbar sx={{ flexWrap: 'wrap', gap: 1.5, py: 2 }}>
            <IconButton
              edge="start"
              aria-label="Open the menu"
              onClick={() => setOpen(true)}
              sx={{ display: { md: 'none' } }}
            >
              <MenuIcon />
            </IconButton>
            <Typography variant="h1" sx={{ flex: '1 1 200px', minWidth: 0, overflowWrap: 'anywhere' }}>
              {heading}
            </Typography>
            <Search />
          </Toolbar>
        </AppBar>
        {children}
      </Box>
    </Box>
  )
}
