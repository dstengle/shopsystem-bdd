import ExpandMore from '@mui/icons-material/ExpandMore'
import Close from '@mui/icons-material/Close'
import ArrowBack from '@mui/icons-material/ArrowBack'
import ChevronRight from '@mui/icons-material/ChevronRight'
import OpenInFull from '@mui/icons-material/OpenInFull'
import {
  Accordion, AccordionDetails, AccordionSummary, Alert, Box, Breadcrumbs, Button, ButtonBase, Card, Chip, Collapse,
  CssBaseline, Drawer, IconButton, Link, Paper, Stack, ToggleButton, ToggleButtonGroup, Typography, useMediaQuery,
} from '@mui/material'
import { ThemeProvider, useTheme } from '@mui/material/styles'
import { useEffect, useRef, useState } from 'react'
import raw from './data.json'
import { theme } from './theme.ts'

type Way = 'beside' | 'through'
interface Thing {
  id: string; kind: string; title: string; status: string; links: [string, string][]
  fields: Record<string, unknown>; notes: string[]; lines: string[][]; origin?: string; thin?: boolean
}
const T = raw as unknown as Record<string, Thing>
const START = 'i1861'
const KIND: Record<string, string> = { item: 'Item', quote: 'Your words', decision: 'Decision', epic: 'Epic', batch: 'Batch', finding: 'Review finding' }
const GROUPS: Record<string, string> = {
  quotes: 'Your words', decisions: 'Decisions it follows', epic: 'Part of', batches: 'Built in', 'waits for': 'Waits for',
  'waited for by': 'Waiting for this', 'merged into': 'Taken over by', items: 'Items', findings: 'Found in review',
  'led to': 'What these words led to', 'bears on': 'Items that follow it', replaces: 'Replaces',
}
const short = (s: string, n = 90) => (s.length > n ? s.slice(0, s.lastIndexOf(' ', n)) + ' …' : s)
const label = (t: Thing) => (t.kind === 'item' || t.kind === 'quote' || t.kind === 'finding' ? `${KIND[t.kind]} ${name(t)}` : name(t).replace(/^./, (c) => c.toUpperCase()))
const name = (t: Thing) => (t.kind === 'finding' ? t.id.replace('/', ' ') : t.id)

function raisedBy(t: Thing): string {
  const o = t.origin ? T[t.origin] : undefined
  if (!o) return 'not known'
  if (o.kind === 'quote') return 'human'
  if (o.kind === 'finding' || o.kind === 'batch') return 'self'
  return raisedBy(o)
}
/** The chain back: an item's origin, a finding's item, a quote where it ends. */
function chain(t: Thing): Thing[] {
  const out: Thing[] = []
  let at: Thing | undefined = t
  while (at && !out.includes(at)) {
    out.unshift(at)
    const next: string | undefined = at.origin ?? (at.kind === 'finding' ? at.links.find(([l]) => l === 'items')?.[1] : undefined)
    at = next ? T[next] : undefined
  }
  return out
}

function Status({ status }: { status: string }) {
  if (!status) return null
  const color = ['ready', 'delivered', 'merged', 'accepted', 'fixed'].includes(status) ? 'ready' : status === 'needs-input' ? 'needsPerson' : 'waiting'
  return <Chip component="span" size="small" label={status} color={color} />
}

function Chain({ thing, go }: { thing: Thing; go: (id: string) => void }) {
  const steps = chain(thing)
  if (steps.length < 2) return <Typography variant="body2" color="text.secondary">Where it came from is not known.</Typography>
  return (
    <Box component="ol" aria-label="Where it came from" sx={{ display: 'flex', flexDirection: { xs: 'column', md: 'row' }, alignItems: 'stretch', gap: 1, p: 0, m: 0, listStyle: 'none' }}>
      {steps.map((s, i) => {
        const here = s === thing
        return (
          <Box component="li" key={s.id} sx={{ display: 'flex', flexDirection: { xs: 'column', md: 'row' }, alignItems: { md: 'center' }, gap: 1, flex: { md: '1 1 0' }, minWidth: 0 }}>
            <Paper variant="outlined" component={here ? 'div' : ButtonBase} {...(here ? { 'aria-current': 'true' } : { onClick: () => go(s.id) })}
              sx={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-start', justifyContent: 'flex-start', textAlign: 'left', p: 1.25, width: 1, height: { md: 1 }, borderColor: here ? 'primary.main' : 'divider', borderWidth: here ? 2 : 1, ...(here ? {} : { '&:hover, &:focus-visible': { borderColor: 'primary.main' } }) }}>
              <Typography variant="body2" color="text.secondary">{i === 0 && s.kind === 'quote' ? 'You said' : here ? 'This ' + KIND[s.kind].toLowerCase() : label(s)}</Typography>
              <Typography variant="body2">{s.kind === 'quote' ? `“${short(s.title, 80)}”` : short(s.title, 80)}</Typography>
            </Paper>
            {i < steps.length - 1 && <ChevronRight aria-hidden sx={{ color: 'text.secondary', alignSelf: 'center', transform: { xs: 'rotate(90deg)', md: 'none' }, flexShrink: 0 }} />}
          </Box>
        )
      })}
    </Box>
  )
}

function Header({ thing, narrow, level }: { thing: Thing; narrow?: boolean; level: 'h1' | 'h2' }) {
  const [open, setOpen] = useState(false)
  const fields = Object.entries(thing.fields).filter(([, v]) => v !== null && v !== undefined && v !== '' && v !== '-')
  const counts = Object.entries(GROUPS).map(([k, label]) => [label, thing.links.filter(([l]) => l === k).length] as const).filter(([, n]) => n)
  return (
    <Card variant="outlined" component="header" sx={{ p: { xs: 2, sm: narrow ? 2 : 3 } }}>
      <Stack direction="row" spacing={1} sx={{ alignItems: 'center', mb: 1, flexWrap: 'wrap' }} useFlexGap>
        <Typography variant="body2" color="text.secondary">{label(thing)}</Typography>
        <Status status={thing.status} />
        {thing.kind === 'item' && <Chip size="small" variant="outlined" label={`raised by ${raisedBy(thing)}`} />}
      </Stack>
      <Typography variant={narrow ? 'h3' : 'h2'} component={level} tabIndex={-1} sx={{ overflowWrap: 'anywhere', outline: 0 }}>{thing.kind === 'quote' ? `“${thing.title}”` : thing.title}</Typography>
      {fields.length > 0 && (
        <>
          <Button size="small" onClick={() => setOpen(!open)} aria-expanded={open} endIcon={<ExpandMore sx={{ transform: open ? 'rotate(180deg)' : 'none' }} />} sx={{ mt: 1, ml: -0.5 }}>
            {open ? 'Fewer details' : 'All details'}
          </Button>
          <Collapse in={open}>
            <Box component="dl" sx={{ display: 'grid', gridTemplateColumns: 'max-content 1fr', columnGap: 2, rowGap: 0.5, m: 0, mt: 1 }}>
              {[...fields, ...counts].map(([k, v]) => (
                <Box key={k} sx={{ display: 'contents' }}>
                  <Typography component="dt" variant="body2" color="text.secondary">{k}</Typography>
                  <Typography component="dd" variant="body2" sx={{ m: 0, overflowWrap: 'anywhere' }}>{String(v)}</Typography>
                </Box>
              ))}
            </Box>
          </Collapse>
        </>
      )}
    </Card>
  )
}

function Connected({ thing, go, narrow, shown }: { thing: Thing; go: (id: string) => void; narrow?: boolean; shown?: string }) {
  const groups = Object.entries(GROUPS).map(([k, label]) => [k, label, [...new Set(thing.links.filter(([l]) => l === k).map(([, b]) => b))]] as const).filter(([, , ids]) => ids.length)
  if (!groups.length) return <Typography color="text.secondary">Nothing else is connected to it yet.</Typography>
  return (
    <Box sx={{ display: 'grid', gap: 2, gridTemplateColumns: narrow ? '1fr' : 'repeat(auto-fill, minmax(min(100%, 300px), 1fr))', alignItems: 'start' }}>
      {groups.map(([k, label, ids]) => <Group key={thing.id + k} label={label} ids={ids} go={go} shown={shown} />)}
    </Box>
  )
}
function Group({ label, ids, go, shown }: { label: string; ids: string[]; go: (id: string) => void; shown?: string }) {
  const [all, setAll] = useState(false)
  const seen = all ? ids : ids.slice(0, 4)
  return (
    <Box component="section" aria-label={label}>
      <Typography variant="h3" sx={{ mb: 1 }}>{label}{ids.length > 1 ? ` (${ids.length})` : ''}</Typography>
      <Stack spacing={1}>
        {seen.map((id) => {
          const t = T[id]
          return (
            <Paper key={id} variant="outlined" component={ButtonBase} onClick={() => go(id)} aria-pressed={shown === id}
              sx={{ display: 'block', textAlign: 'left', width: 1, p: 1.25, borderColor: shown === id ? 'primary.main' : 'divider', '&:hover, &:focus-visible': { borderColor: 'primary.main' } }}>
              <Stack direction="row" spacing={1} sx={{ alignItems: 'center', mb: 0.25 }}>
                <Typography component="span" variant="body2" color="text.secondary">{name(t)}</Typography>
                <Status status={t.status} />
              </Stack>
              <Typography component="span" variant="body2" sx={{ overflowWrap: 'anywhere' }}>{t.kind === 'quote' ? `“${short(t.title)}”` : short(t.title)}</Typography>
            </Paper>
          )
        })}
        {ids.length > 4 && <Button size="small" onClick={() => setAll(!all)} sx={{ alignSelf: 'start' }}>{all ? 'Show fewer' : `Show all ${ids.length}`}</Button>}
      </Stack>
    </Box>
  )
}

function Text({ thing }: { thing: Thing }) {
  if (!thing.thin && !thing.lines.length && !thing.notes.length) return null
  if (thing.thin) return <Alert severity="info">The sketch holds only this item's title and status.</Alert>
  const label = { quote: 'What you wrote, in full', decision: 'What was decided', epic: 'Its goal', finding: 'What the reviewer saw' }[thing.kind] ?? 'Notes'
  return (
    <Box>
      {thing.lines.length > 0 && (
        <Accordion variant="outlined" disableGutters>
          <AccordionSummary expandIcon={<ExpandMore />}><Typography variant="h3" component="h2">What it asks for ({thing.lines.length})</Typography></AccordionSummary>
          <AccordionDetails>{thing.lines.map(([id, title, line]) => (
            <Box key={id} sx={{ mb: 1.5 }}><Typography variant="body2" sx={{ fontWeight: 600 }}>{title}</Typography><Typography variant="body2" color="text.secondary">{line}</Typography></Box>
          ))}</AccordionDetails>
        </Accordion>
      )}
      {thing.notes.length > 0 && (
        <Accordion variant="outlined" disableGutters defaultExpanded={thing.kind !== 'item'}>
          <AccordionSummary expandIcon={<ExpandMore />}><Typography variant="h3" component="h2">{label}{thing.kind === 'item' ? ` (${thing.notes.length})` : ''}</Typography></AccordionSummary>
          <AccordionDetails>{thing.notes.map((n, i) => <Typography key={i} variant="body2" sx={{ mb: 1.5, whiteSpace: 'pre-wrap', overflowWrap: 'anywhere' }}>{n}</Typography>)}</AccordionDetails>
        </Accordion>
      )}
    </Box>
  )
}

function Page({ thing, go, narrow, shown }: { thing: Thing; go: (id: string) => void; narrow?: boolean; shown?: string }) {
  const from = thing.kind === 'item' || thing.kind === 'finding'
  return (
    <Stack spacing={3}>
      <Header key={thing.id} thing={thing} narrow={narrow} level={narrow ? 'h2' : 'h1'} />
      {from && !narrow && <Box component="section"><Typography variant="h2" sx={{ mb: 1.5, fontSize: 18 }}>Where it came from</Typography><Chain thing={thing} go={go} /></Box>}
      {narrow && <Text key={thing.id} thing={thing} />}
      <Box component="section"><Typography variant="h2" sx={{ mb: 1.5, fontSize: 18 }}>Connected to</Typography><Connected thing={thing} go={go} narrow={narrow} shown={shown} /></Box>
      {!narrow && <Text key={thing.id} thing={thing} />}
    </Stack>
  )
}

function read(): { way: Way; path: string[]; peek?: string } {
  const [way, path, peek] = decodeURIComponent(location.hash.slice(1)).split('|')
  const ids = (path ?? '').split('>').filter((i) => T[i])
  return { way: way === 'through' ? 'through' : 'beside', path: ids.length ? ids : [START], peek: peek && T[peek] ? peek : undefined }
}

function Sketch() {
  const [at, setAt] = useState(read)
  const wide = useMediaQuery(useTheme().breakpoints.up('lg'))
  const main = useRef<HTMLDivElement>(null)
  const moved = useRef(false)
  useEffect(() => { const f = () => setAt(read()); addEventListener('hashchange', f); return () => removeEventListener('hashchange', f) }, [])
  const to = (way: Way, path: string[], peek?: string) => { moved.current = true; location.hash = encodeURIComponent([way, path.join('>'), peek ?? ''].join('|')) }
  const here = T[at.path[at.path.length - 1]]
  useEffect(() => { document.title = `${name(here)} - sketch`; if (moved.current) { scrollTo(0, 0); main.current?.querySelector<HTMLElement>('h1')?.focus() } }, [here])
  const go = (id: string) => {
    if (at.way === 'beside') return to('beside', at.path, id === here.id ? undefined : id)
    const i = at.path.indexOf(id)
    to('through', i >= 0 ? at.path.slice(0, i + 1) : [...at.path, id])
  }
  const peek = at.way === 'beside' && at.peek ? T[at.peek] : undefined
  const panel = peek && (
    <Box sx={{ p: 2 }}>
      <Stack direction="row" sx={{ justifyContent: 'space-between', mb: 1.5 }}>
        <Button size="small" startIcon={<OpenInFull />} onClick={() => to('beside', [peek.id])}>Open its page</Button>
        <IconButton aria-label="Close" onClick={() => to('beside', at.path)}><Close /></IconButton>
      </Stack>
      <Page thing={peek} go={go} narrow />
    </Box>
  )
  return (
    <>
      <Box component="aside" aria-label="The sketch" sx={{ bgcolor: 'primary.main', color: 'primary.contrastText', px: { xs: 2, sm: 3 }, py: 1, display: 'flex', flexWrap: 'wrap', gap: 1.5, alignItems: 'center' }}>
        <Typography variant="body2" sx={{ flex: '1 1 240px' }}>Sketch: real shop data of 22 December, nothing you do here changes the shop.</Typography>
        <ToggleButtonGroup size="small" exclusive value={at.way} aria-label="Which way to try" onChange={(_, w: Way | null) => w && to(w, [here.id])} sx={{ bgcolor: 'background.paper' }}>
          <ToggleButton value="beside">A. Look beside</ToggleButton>
          <ToggleButton value="through">B. Go through</ToggleButton>
        </ToggleButtonGroup>
        <Button size="small" variant="outlined" color="inherit" onClick={() => to(at.way, [START])}>Start again</Button>
      </Box>
      <Box sx={{ display: 'flex', alignItems: 'flex-start' }}>
        <Box component="main" ref={main} sx={{ flex: 1, minWidth: 0, maxWidth: 1180, mx: 'auto', px: { xs: 2, sm: 3 }, py: 3 }}>
          {at.way === 'through' && at.path.length > 1 && (
            <Stack direction="row" spacing={1} sx={{ alignItems: 'center', mb: 2 }}>
              <IconButton aria-label="Back one step" onClick={() => to('through', at.path.slice(0, -1))}><ArrowBack /></IconButton>
              <Breadcrumbs aria-label="How you got here" maxItems={wide ? 8 : 3}>
                {at.path.map((id, i) => i === at.path.length - 1 ? <Typography key={id} variant="body2" color="text.primary">{name(T[id])}</Typography>
                  : <Link key={id} component="button" variant="body2" onClick={() => to('through', at.path.slice(0, i + 1))}>{name(T[id])}</Link>)}
              </Breadcrumbs>
            </Stack>
          )}
          <Page thing={here} go={go} shown={peek?.id} />
        </Box>
        {wide && peek && <Paper square variant="outlined" component="aside" aria-label={`Beside: ${name(peek)}`} sx={{ width: 440, flexShrink: 0, position: 'sticky', top: 0, height: '100vh', overflowY: 'auto', borderWidth: '0 0 0 1px' }}>{panel}</Paper>}
      </Box>
      {!wide && <Drawer anchor="bottom" open={!!peek} onClose={() => to('beside', at.path)} slotProps={{ paper: { sx: { height: '88vh', borderRadius: '12px 12px 0 0' } } }}>{panel}</Drawer>}
    </>
  )
}
export function App() { return <ThemeProvider theme={theme}><CssBaseline /><Sketch /></ThemeProvider> }
