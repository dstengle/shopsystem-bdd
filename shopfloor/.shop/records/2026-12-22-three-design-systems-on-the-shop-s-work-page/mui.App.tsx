import { useState } from 'react'
import { AppBar, Box, Button, Card, CardContent, Chip, Dialog, DialogActions, DialogContent, DialogTitle, Drawer, IconButton, LinearProgress, Link, List, ListItemButton, ListItemIcon, ListItemText, MenuItem, Stack, Tab, Table, TableBody, TableCell, TableHead, TableRow, Tabs, TextField, Toolbar, Typography, useColorScheme } from '@mui/material'
import { AccountTree, Checklist, Close, DarkMode, Flag, TrackChanges, ViewKanban } from '@mui/icons-material'
import { building, completed, epics, items, matches, nav, percent, type Item } from './shop'
const icons = [ViewKanban, TrackChanges, Checklist, Flag, AccountTree]
const colour = (s: string) => (s === 'delivered' || s === 'done' || s === 'merged' ? 'success' : s === 'ready' || s === 'building' || s === 'in-batch' ? 'primary' : 'default')
const Status = ({ s }: { s: string }) => <Chip size="small" label={s} color={colour(s)} variant={colour(s) === 'default' ? 'outlined' : 'filled'} />
function Rows({ rows, open }: { rows: (Item & { batch?: string })[]; open: (i: Item) => void }) {
  return <Table size="small"><TableHead><TableRow><TableCell>Item</TableCell><TableCell>Title</TableCell><TableCell>Value</TableCell><TableCell>Status</TableCell></TableRow></TableHead>
    <TableBody>{rows.map((i) => <TableRow key={i.id} hover><TableCell><Link component="button" onClick={() => open(i)}>{i.id}</Link></TableCell><TableCell>{i.title}</TableCell><TableCell>{i.value.replace('-value', '')}</TableCell><TableCell><Status s={i.status} /></TableCell></TableRow>)}</TableBody></Table>
}
export default function App() {
  const [q, setQ] = useState(''); const [tab, setTab] = useState(0); const [item, setItem] = useState<Item | null>(null); const [adding, setAdding] = useState(false)
  const { mode, setMode } = useColorScheme()
  return <Box sx={{ display: 'flex' }}>
    <Drawer variant="permanent" sx={{ width: 220, '& .MuiDrawer-paper': { width: 220 } }}><Toolbar><Typography variant="h6">shopsystem-bdd</Typography></Toolbar>
      <List component="nav" aria-label="Shop">{nav.map((n, k) => { const I = icons[k]; return <ListItemButton key={n} selected={k === 0}><ListItemIcon sx={{ minWidth: 36 }}><I fontSize="small" /></ListItemIcon><ListItemText primary={n} /></ListItemButton> })}</List></Drawer>
    <Box sx={{ flex: 1, minWidth: 0 }}>
      <AppBar position="sticky" color="inherit" elevation={0} sx={{ borderBottom: 1, borderColor: 'divider' }}><Toolbar sx={{ gap: 2 }}><Typography variant="h5" component="h1" sx={{ flex: 1 }}>Work</Typography>
        <TextField size="small" label="Filter items" value={q} onChange={(e) => setQ(e.target.value)} /><IconButton aria-label="Dark mode" onClick={() => setMode(mode === 'dark' ? 'light' : 'dark')}><DarkMode /></IconButton><Button variant="contained" onClick={() => setAdding(true)}>New item</Button></Toolbar></AppBar>
      <Stack component="main" spacing={3} sx={{ p: 3 }}>
        <Box sx={{ display: 'grid', gridTemplateColumns: '3fr 2fr', gap: 3 }}>
          <Card variant="outlined"><CardContent><Stack direction="row" spacing={1} sx={{ mb: 1, alignItems: 'center' }}><Typography variant="h6" component="h2">Being built: {building.id}</Typography><Status s={building.status} /></Stack><Rows rows={building.items} open={setItem} /></CardContent></Card>
          <Card variant="outlined"><CardContent><Typography variant="h6" component="h2" sx={{ mb: 1 }}>Goals</Typography><Stack spacing={1.5}>{epics.slice(-5).map((e) => <Box key={e.id}><Stack direction="row" sx={{ justifyContent: 'space-between' }}><Typography variant="body2" noWrap>{e.title}</Typography><Typography variant="body2" color="text.secondary" sx={{ ml: 1 }}>{e.done}/{e.total}</Typography></Stack><LinearProgress variant="determinate" value={percent(e)} aria-label={e.title} /></Box>)}</Stack></CardContent></Card>
        </Box>
        <Card variant="outlined"><Tabs value={tab} onChange={(_, v) => setTab(v)} sx={{ px: 2 }}><Tab label={`Prioritized (${items.length})`} /><Tab label={`Completed (${completed.length})`} /></Tabs><CardContent><Rows rows={(tab ? completed : items).filter((i) => matches(i, q))} open={setItem} /></CardContent></Card>
      </Stack></Box>
    <Drawer anchor="right" open={!!item} onClose={() => setItem(null)} slotProps={{ paper: { sx: { width: 440, p: 3 }, 'aria-label': item?.id } }}>{item && <Stack spacing={2}><Stack direction="row" sx={{ justifyContent: 'space-between' }}><Typography variant="h6" component="h2">{item.id}</Typography><IconButton aria-label="Close" onClick={() => setItem(null)}><Close /></IconButton></Stack><Typography>{item.title}</Typography><Stack direction="row" spacing={1}><Status s={item.status} /><Chip size="small" variant="outlined" label={item.value} /><Chip size="small" variant="outlined" label={item.size} /></Stack><Typography variant="body2" color="text.secondary">{item.note}</Typography></Stack>}</Drawer>
    <Dialog open={adding} onClose={() => setAdding(false)} fullWidth maxWidth="sm"><DialogTitle>New item</DialogTitle><DialogContent><Stack spacing={2} sx={{ mt: 1 }}><TextField label="Title" autoFocus required /><TextField label="Why" multiline rows={3} /><TextField select label="Goal" defaultValue={epics[0].id}>{epics.map((e) => <MenuItem key={e.id} value={e.id}>{e.title}</MenuItem>)}</TextField></Stack></DialogContent><DialogActions><Button onClick={() => setAdding(false)}>Cancel</Button><Button variant="contained" onClick={() => setAdding(false)}>Add item</Button></DialogActions></Dialog>
  </Box>
}
