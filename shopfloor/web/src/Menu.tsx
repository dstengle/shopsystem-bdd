import AccountTreeOutlined from '@mui/icons-material/AccountTreeOutlined'
import AdjustOutlined from '@mui/icons-material/AdjustOutlined'
import FlagOutlined from '@mui/icons-material/FlagOutlined'
import NotesOutlined from '@mui/icons-material/NotesOutlined'
import ViewKanbanOutlined from '@mui/icons-material/ViewKanbanOutlined'
import Box from '@mui/material/Box'
import Link from '@mui/material/Link'
import List from '@mui/material/List'
import ListItem from '@mui/material/ListItem'
import ListItemButton from '@mui/material/ListItemButton'
import ListItemIcon from '@mui/material/ListItemIcon'
import ListItemText from '@mui/material/ListItemText'

// the entries of the menu of the pages Python writes (plugin/scripts/spec_page_shell.py, MENU); a test holds them alike
const ENTRIES = [
  { shown: 'Work', to: '/?work', Icon: ViewKanbanOutlined },
  { shown: 'Product', to: '/', Icon: AdjustOutlined },
  { shown: 'Requirements', to: '/#what-it-does', Icon: NotesOutlined },
  { shown: 'Goals', to: '/#started-epics', Icon: FlagOutlined },
  { shown: 'Decisions', to: '/?search=decision', Icon: AccountTreeOutlined },
]

/** The menu every page has: the shop's name, a link for the front page, over the entries, the one at `here` marked. */
export function Menu({ shop, here }: { shop: string; here?: string }) {
  return (
    <Box component="nav" aria-label="Shop" sx={{ px: 1, py: 3 }}>
      <Link href="/" variant="h3" color="textPrimary" underline="hover" sx={{ display: 'block', px: 2, pb: 1 }}>
        {shop}
      </Link>
      <List>
        {ENTRIES.map(({ shown, to, Icon }) => (
          <ListItem key={to} disablePadding>
            <ListItemButton
              component="a"
              href={to}
              selected={to === here}
              aria-current={to === here ? 'page' : undefined}
              sx={{ borderRadius: 1 }}
            >
              <ListItemIcon sx={{ minWidth: 36 }}>
                <Icon fontSize="small" />
              </ListItemIcon>
              <ListItemText primary={shown} />
            </ListItemButton>
          </ListItem>
        ))}
      </List>
    </Box>
  )
}
