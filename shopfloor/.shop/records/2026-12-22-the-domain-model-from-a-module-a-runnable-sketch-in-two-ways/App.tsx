import Close from '@mui/icons-material/Close'
import ExpandMore from '@mui/icons-material/ExpandMore'
import {
  Accordion, AccordionDetails, AccordionSummary, Alert, Box, Button, ButtonBase, Card, Chip, CssBaseline, Drawer, IconButton, InputAdornment,
  Link, List, ListItemButton, ListItemText, Paper, Stack, TextField, ToggleButton, ToggleButtonGroup, Typography, useMediaQuery,
} from '@mui/material'
import { ThemeProvider, useTheme } from '@mui/material/styles'
import { useEffect, useRef, useState } from 'react'
import raw from './model.json'
import { theme } from './theme.ts'

interface Obj { name: string; module: string; of: string; attrs: [string, string[]][]; moves: [string, string][]; rels: [string, string, string][]; used: [string, string][]; reqs: string[]; word: string }
interface Op { name: string; takes: string[]; gives: string; refuses: string[]; reqs: string[]; word: string }
interface Svc { name: string; module: string; ops: Op[]; word: string }
interface Mod { name: string; title: string; purpose: string; objects: string[]; services: string[]; others: [string, string][]; map?: { nodes: [string, number, number][]; edges: [string, string, string][] } }
const D = raw as unknown as { modules: Record<string, Mod>; objects: Record<string, Obj>; services: Record<string, Svc>; reqs: Record<string, [string, string]> }
type Way = 'map' | 'list'
type Go = (id: string) => void
const cap = (s: string) => s.replace(/^./, (c) => c.toUpperCase())
const many: Record<string, string> = { one: 'one', many: 'any number', 'one, optional': 'at most one' }
// ids: o:<object>, s:<service>, p:<service>|<operation>, r:<requirement>
function there(id: string) {
  const [k, n] = [id[0], id.slice(2)]
  if (k === 'o') return !!D.objects[n]
  if (k === 's') return !!D.services[n]
  if (k === 'p') return !!D.services[n.split('|')[0]]?.ops.some((p) => p.name === n.split('|')[1])
  return k === 'r' && !!D.reqs[n]
}

const NAMES = [...Object.keys(D.objects)].filter((n) => n.length > 2).sort((a, b) => b.length - a.length)
const WORDS = new RegExp(`\\b(${NAMES.map((n) => n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|')})(?:e?s)?\\b`, 'g')
/** A rule's sentence, each word that names a thing of the model a link to it. */
function Sentence({ text, go, here }: { text: string; go: Go; here?: string }) {
  const out: React.ReactNode[] = []
  let at = 0
  for (const m of text.matchAll(WORDS)) {
    if (m.index > at) out.push(text.slice(at, m.index))
    out.push(m[1] === here ? <b key={m.index}>{m[0]}</b>
      : <Link key={m.index} component="button" onClick={() => go(`o:${m[1]}`)} sx={{ font: 'inherit', verticalAlign: 'baseline', textDecorationStyle: 'dotted' }}>{m[0]}</Link>)
    at = m.index + m[0].length
  }
  out.push(text.slice(at))
  return <>{out}</>
}

function Block({ title, children }: { title: string; children: React.ReactNode }) {
  return <Box component="section" sx={{ mb: 2.5 }}><Typography variant="h3" component="h3" sx={{ mb: 0.75 }}>{title}</Typography>{children}</Box>
}
function Thing({ n, go }: { n: string; go: Go }) {
  return D.objects[n] ? <Link component="button" variant="body2" onClick={() => go(`o:${n}`)} sx={{ verticalAlign: 'baseline' }}>{n}</Link> : <span>{n}</span>
}
function Some<T>({ all, first = 6, draw }: { all: T[]; first?: number; draw: (x: T, i: number) => React.ReactNode }) {
  const [open, setOpen] = useState(false)
  return <>{(open ? all : all.slice(0, first)).map(draw)}{all.length > first && <Button size="small" onClick={() => setOpen(!open)}>{open ? 'Fewer' : `All ${all.length}`}</Button>}</>
}
function Rules({ ids, go, here, title }: { ids: string[]; go: Go; here?: string; title: string }) {
  if (!ids.length) return null
  return (
    <Block title={`${title} (${ids.length})`}>
      <Some all={ids} first={5} draw={(r) => (
        <Box key={r} sx={{ mb: 1.25, pl: 1.25, borderLeft: 2, borderColor: 'divider' }}>
          <Link component="button" variant="body2" onClick={() => go(`r:${r}`)} sx={{ textAlign: 'left', fontWeight: 600 }}>{D.reqs[r][0]}</Link>
          <Typography variant="body2" color="text.secondary"><Sentence text={D.reqs[r][1]} go={go} here={here} /></Typography>
        </Box>
      )} />
    </Block>
  )
}
function Head({ kind, name, word, module }: { kind: string; name: string; word?: string; module?: string }) {
  return (
    <Box sx={{ mb: 2.5 }}>
      <Typography variant="body2" color="text.secondary">{kind}{module ? ` of ${D.modules[module].title.toLowerCase()}` : ''}</Typography>
      <Typography variant="h2" component="h2" tabIndex={-1} sx={{ outline: 0, overflowWrap: 'anywhere' }}>{cap(name)}</Typography>
      {word && <Typography sx={{ mt: 0.75 }}>{word}</Typography>}
    </Box>
  )
}
function Statuses({ o }: { o: Obj }) {
  const [k, all] = o.attrs.find(([a]) => a === 'status') ?? ['', []]
  if (!k || !o.moves.length) return null
  return (
    <Block title="How its status moves">
      {all.filter((s) => o.moves.some(([a]) => a === s)).map((s) => (
        <Stack key={s} direction="row" spacing={0.75} useFlexGap sx={{ flexWrap: 'wrap', alignItems: 'center', mb: 0.75 }}>
          <Chip size="small" label={s} color="ready" /><Typography variant="body2" component="span">to</Typography>
          {o.moves.filter(([a]) => a === s).map(([, b]) => <Chip key={b} size="small" variant="outlined" label={b} />)}
        </Stack>
      ))}
    </Block>
  )
}
function Detail({ id, go }: { id: string; go: Go }) {
  const [k, n] = [id[0], id.slice(2)]
  if (k === 'o') {
    const o = D.objects[n]
    const acts = Object.values(D.services).flatMap((s) => s.ops.filter((p) => p.takes.includes(n) || p.gives.replace(/^(the|every|a) /, '') === n).map((p) => [s.name, p] as const))
    const words = [...new Set(o.rels.map(([p]) => p))]
    return (
      <>
        <Head kind={o.of ? `A kind of ${o.of}` : 'A thing'} name={n} word={o.word} module={o.module} />
        <Statuses o={o} />
        {o.attrs.filter(([a]) => a !== 'status' || !o.moves.length).length > 0 && <Block title="What is said of it">{o.attrs.filter(([a]) => a !== 'status' || !o.moves.length).map(([a, v], i) => <Typography key={a + i} variant="body2"><b>{cap(a)}</b>{v.length ? `: ${v.join(', ')}` : ''}</Typography>)}</Block>}
        {words.length > 0 && <Block title="How it relates to other things"><Some all={words} first={7} draw={(p) => (
          <Typography key={p} variant="body2" sx={{ mb: 0.5 }}>{cap(p)} {o.rels.filter(([q]) => q === p).map(([, t, c], i) => <span key={t + i}>{i ? ', ' : ''}<Thing n={t} go={go} />{c && c !== 'many' ? ` (${many[c] ?? c})` : ''}</span>)}</Typography>
        )} /></Block>}
        {o.used.length > 0 && <Block title={`What refers to it (${o.used.length})`}><Some all={o.used} first={5} draw={([a, p]) => <Typography key={a + p} variant="body2"><Thing n={a} go={go} /> {p} it</Typography>} /></Block>}
        {acts.length > 0 && <Block title={`What can be done with it (${acts.length})`}><Some all={acts} first={6} draw={([s, p]) => <Typography key={s + p.name} variant="body2" sx={{ mb: 0.25 }}><Link component="button" variant="body2" onClick={() => go(`p:${s}|${p.name}`)}>{cap(p.name)}</Link> <Typography component="span" variant="body2" color="text.secondary">{s}</Typography></Typography>} /></Block>}
        <Rules ids={o.reqs} go={go} here={n} title="Rules that speak of it" />
      </>
    )
  }
  if (k === 's') {
    const s = D.services[n]
    return <><Head kind="A service" name={n} word={s.word} module={s.module} /><Block title={`What it does (${s.ops.length})`}><Some all={s.ops} first={14} draw={(p) => <Typography key={p.name} variant="body2" sx={{ mb: 0.5 }}><Link component="button" variant="body2" onClick={() => go(`p:${n}|${p.name}`)}>{cap(p.name)}</Link>{p.reqs.length ? ` · ${p.reqs.length} rules` : ''}</Typography>} /></Block></>
  }
  if (k === 'p') {
    const [s, q] = n.split('|')
    const p = D.services[s].ops.find((x) => x.name === q)!
    const gives = p.gives.replace(/^(the|every|a) /, '')
    return (
      <>
        <Head kind={`What the ${s} service does`} name={q} word={p.word} module={D.services[s].module} />
        {p.takes.length > 0 && <Block title="It takes"><Typography variant="body2">{p.takes.map((t, i) => <span key={t}>{i ? ', ' : ''}<Thing n={t} go={go} /></span>)}</Typography></Block>}
        {p.gives && <Block title="It gives back"><Typography variant="body2"><Thing n={gives} go={go} /></Typography></Block>}
        {p.refuses.length > 0 && <Block title="It refuses">{p.refuses.map((t) => <Typography key={t} variant="body2">{cap(t)}</Typography>)}</Block>}
        <Rules ids={p.reqs} go={go} title="Rules it keeps" />
        <Link component="button" variant="body2" onClick={() => go(`s:${s}`)}>All of {s}</Link>
      </>
    )
  }
  const [title, text] = D.reqs[n]
  const [c, r] = n.split('#')
  return (
    <>
      <Box sx={{ mb: 2 }}><Typography variant="body2" color="text.secondary">Rule {r} of {c}</Typography><Typography variant="h2" component="h2" tabIndex={-1} sx={{ outline: 0 }}>{title}</Typography></Box>
      <Typography sx={{ mb: 2.5 }}><Sentence text={text} go={go} /></Typography>
      <Typography variant="body2" color="text.secondary">Each underlined word is a thing of the model: choose one to see what it is and every rule about it.</Typography>
    </>
  )
}

const W = 1000, H = 640
function Map({ m, go, shown }: { m: Mod; go: Go; shown?: string }) {
  const [over, setOver] = useState<string>()
  if (!m.map) return <Alert severity="info">This module has no things of its own to draw: it holds {m.services.length} services.</Alert>
  const near = over ?? (shown?.startsWith('o:') ? shown.slice(2) : undefined)
  const at = Object.fromEntries(m.map.nodes.map(([n, x, y]) => [n, [x, y]]))
  const wide = (n: string) => Math.max(76, n.length * 8.4 + 26)
  const touches = (n: string) => !near || n === near || m.map!.edges.some(([a, b]) => (a === near && b === n) || (b === near && a === n))
  return (
    <Paper variant="outlined" sx={{ overflowX: 'auto', borderRadius: 3 }}>
      <Box component="svg" viewBox={`0 0 ${W} ${H}`} role="group" aria-label={`The main things of ${m.title.toLowerCase()} and how they relate`} sx={{ display: 'block', width: 1, minWidth: 720 }}>
        {m.map.edges.map(([a, b, p]) => {
          const [[x1, y1], [x2, y2]] = [at[a], at[b]]
          const lit = near === a || near === b
          return (
            <g key={a + b}>
              <Box component="line" x1={x1} y1={y1} x2={x2} y2={y2} sx={{ stroke: 'currentColor', color: lit ? 'primary.main' : 'divider', strokeWidth: lit ? 2 : 1.25 }} />
              {lit && <Box component="text" x={(x1 + x2) / 2} y={(y1 + y2) / 2 - 4} sx={{ fill: 'var(--mui-palette-text-secondary)', fontSize: 13, textAnchor: 'middle', paintOrder: 'stroke', stroke: 'var(--mui-palette-background-paper)', strokeWidth: 5 }}>{near === a ? `${p} →` : `← ${p}`}</Box>}
            </g>
          )
        })}
        {m.map.nodes.map(([n, x, y]) => {
          const w = wide(n), on = shown === `o:${n}`
          return (
            <Box component="g" key={n} role="button" tabIndex={0} aria-label={n} aria-pressed={on} onClick={() => go(`o:${n}`)} onKeyDown={(e: React.KeyboardEvent) => (e.key === 'Enter' || e.key === ' ') && (e.preventDefault(), go(`o:${n}`))}
              onMouseEnter={() => setOver(n)} onMouseLeave={() => setOver(undefined)} onFocus={() => setOver(n)} onBlur={() => setOver(undefined)}
              sx={{ cursor: 'pointer', opacity: touches(n) ? 1 : 0.35, outline: 0, '& rect': { fill: on ? 'var(--mui-palette-primary-main)' : 'var(--mui-palette-background-paper)', stroke: 'var(--mui-palette-primary-main)', strokeWidth: 1.5 }, '&:focus-visible rect': { strokeWidth: 4 }, '& text': { fill: on ? 'var(--mui-palette-primary-contrastText)' : 'var(--mui-palette-text-primary)', fontSize: 15, fontWeight: 600, textAnchor: 'middle' } }}>
              <rect x={x - w / 2} y={y - 18} width={w} height={36} rx={10} /><text x={x} y={y + 5}>{n}</text>
            </Box>
          )
        })}
      </Box>
    </Paper>
  )
}
function Things({ m, go, shown, narrow }: { m: Mod; go: Go; shown?: string; narrow?: boolean }) {
  const [find, setFind] = useState('')
  const all = m.objects.filter((n) => n.includes(find.toLowerCase()) || D.objects[n].word.toLowerCase().includes(find.toLowerCase()))
  const [more, setMore] = useState(false)
  const first = narrow ? 10 : 24
  return (
    <>
      <TextField size="small" fullWidth value={find} onChange={(e) => setFind(e.target.value)} placeholder="A word, or part of one" sx={{ mb: 1.5, maxWidth: 420 }}
        slotProps={{ htmlInput: { 'aria-label': `Find a thing of ${m.title.toLowerCase()}` }, input: { endAdornment: <InputAdornment position="end">{all.length}</InputAdornment> } }} />
      <Box sx={{ display: 'grid', gap: 1, gridTemplateColumns: 'repeat(auto-fill, minmax(min(100%, 250px), 1fr))' }}>
        {(more || find ? all : all.slice(0, first)).map((n) => (
          <Paper key={n} variant="outlined" component={ButtonBase} aria-pressed={shown === `o:${n}`} onClick={() => go(`o:${n}`)}
            sx={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-start', textAlign: 'left', p: 1.25, borderColor: shown === `o:${n}` ? 'primary.main' : 'divider', '&:hover, &:focus-visible': { borderColor: 'primary.main' } }}>
            <Typography component="span" sx={{ fontWeight: 600 }}>{cap(n)}</Typography>
            <Typography component="span" variant="body2" color="text.secondary" sx={{ display: '-webkit-box', WebkitLineClamp: 2, WebkitBoxOrient: 'vertical', overflow: 'hidden' }}>{D.objects[n].word || 'No word for it in the vocabulary'}</Typography>
          </Paper>
        ))}
      </Box>
      {!find && all.length > first && <Button sx={{ mt: 1 }} onClick={() => setMore(!more)}>{more ? 'Fewer' : `All ${all.length} things`}</Button>}
    </>
  )
}
function ModulePage({ m, way, go, shown }: { m: Mod; way: Way; go: Go; shown?: string }) {
  const [rest, setRest] = useState(false)
  return (
    <Stack spacing={3}>
      <Card variant="outlined" component="header" sx={{ p: { xs: 2, sm: 3 } }}>
        <Typography variant="body2" color="text.secondary">Module {m.name}</Typography>
        <Typography variant="h1" tabIndex={-1} sx={{ outline: 0 }}>{m.title}</Typography>
        <Typography sx={{ mt: 1, maxWidth: 720 }}>{m.purpose.split(/(?<=\.)\s/).slice(0, 2).join(' ')}</Typography>
        <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>{m.objects.length} things, {m.services.length} services with {m.services.reduce((a, s) => a + D.services[s].ops.length, 0)} operations</Typography>
      </Card>
      {way === 'map' && m.objects.length > 0 && (
        <Box component="section">
          <Typography variant="h2" sx={{ mb: 0.5, fontSize: 18 }}>{m.map && m.objects.length > m.map.nodes.length ? `Its ${m.map.nodes.length} main things` : 'Its things'}, and how they relate</Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mb: 1.5 }}>Point at one to see its relations, choose it to open it.</Typography>
          <Map m={m} go={go} shown={shown} />
          <Accordion variant="outlined" disableGutters expanded={rest} onChange={() => setRest(!rest)} sx={{ mt: 1.5 }}>
            <AccordionSummary expandIcon={<ExpandMore />}><Typography variant="h3" component="h3">All {m.objects.length} things</Typography></AccordionSummary>
            <AccordionDetails>{rest && <Things m={m} go={go} shown={shown} />}</AccordionDetails>
          </Accordion>
        </Box>
      )}
      {way === 'list' && m.objects.length > 0 && <Box component="section"><Typography variant="h2" sx={{ mb: 1.5, fontSize: 18 }}>Its things, the most connected first</Typography><Things m={m} go={go} shown={shown} /></Box>}
      <Box component="section">
        <Typography variant="h2" sx={{ mb: 1.5, fontSize: 18 }}>What can be done here</Typography>
        <Box sx={{ display: 'grid', gap: 2, gridTemplateColumns: 'repeat(auto-fill, minmax(min(100%, 280px), 1fr))', alignItems: 'start' }}>
          {m.services.map((s) => (
            <Box key={s}>
              <Link component="button" variant="h3" onClick={() => go(`s:${s}`)}>{cap(s)}</Link>
              <Some all={D.services[s].ops} first={6} draw={(p) => <Typography key={p.name} variant="body2"><Link component="button" variant="body2" underline="hover" onClick={() => go(`p:${s}|${p.name}`)}>{cap(p.name)}</Link></Typography>} />
            </Box>
          ))}
        </Box>
      </Box>
    </Stack>
  )
}

function read() {
  const [way, mod, open] = decodeURIComponent(location.hash.slice(1)).split('~')
  return { way: (way === 'list' ? 'list' : 'map') as Way, mod: D.modules[mod] ? mod : 'tracking', open: open && there(open) ? open : undefined }
}
function Sketch() {
  const [at, setAt] = useState(read)
  const wide = useMediaQuery(useTheme().breakpoints.up('lg'))
  const panelRef = useRef<HTMLDivElement>(null)
  useEffect(() => { const f = () => setAt(read()); addEventListener('hashchange', f); return () => removeEventListener('hashchange', f) }, [])
  useEffect(() => { document.title = `${D.modules[at.mod].title} - sketch`; if (at.open) { panelRef.current?.scrollTo?.(0, 0); panelRef.current?.querySelector<HTMLElement>('h2')?.focus({ preventScroll: true }) } }, [at])
  const to = (way: Way, mod: string, open?: string) => { location.hash = encodeURIComponent([way, mod, open ?? ''].join('~')) }
  const go: Go = (id) => to(at.way, at.mod, id)
  const o = at.open
  const home = o ? (o[0] === 'o' ? D.objects[o.slice(2)].module : o[0] === 'r' ? undefined : D.services[o.slice(2).split('|')[0]].module) : undefined
  const panel = o && (
    <Box sx={{ p: 2 }}>
      <Stack direction="row" sx={{ justifyContent: 'space-between', alignItems: 'center', mb: 1, minHeight: 40 }}>
        {home && home !== at.mod ? <Button size="small" onClick={() => to(at.way, home, o)}>Go to its module, {D.modules[home].title.toLowerCase()}</Button> : <span />}
        <IconButton aria-label="Close" onClick={() => to(at.way, at.mod)}><Close /></IconButton>
      </Stack>
      <Detail key={o} id={o} go={go} />
    </Box>
  )
  const mods = Object.values(D.modules).sort((a, b) => b.objects.length - a.objects.length)
  return (
    <>
      <Box component="aside" aria-label="The sketch" sx={{ bgcolor: 'primary.main', color: 'primary.contrastText', px: { xs: 2, sm: 3 }, py: 1, display: 'flex', flexWrap: 'wrap', gap: 1.5, alignItems: 'center' }}>
        <Typography variant="body2" sx={{ flex: '1 1 240px' }}>Sketch: the shop&apos;s real model on 22 December. Nothing here changes the shop.</Typography>
        <ToggleButtonGroup size="small" exclusive value={at.way} aria-label="Which way to try" onChange={(_, w: Way | null) => w && to(w, at.mod, at.open)} sx={{ bgcolor: 'background.paper' }}>
          <ToggleButton value="map">A. Map</ToggleButton><ToggleButton value="list">B. List</ToggleButton>
        </ToggleButtonGroup>
      </Box>
      <Box sx={{ display: 'flex', alignItems: 'flex-start' }}>
        <Box component="nav" aria-label="Modules" sx={{ width: 210, flexShrink: 0, py: 2, display: { xs: 'none', md: 'block' } }}>
          <Typography variant="body2" color="text.secondary" sx={{ px: 2 }}>Modules</Typography>
          <List dense>{mods.map((m) => <ListItemButton key={m.name} selected={m.name === at.mod} aria-current={m.name === at.mod ? 'page' : undefined} onClick={() => to(at.way, m.name)}><ListItemText primary={m.title} secondary={m.objects.length ? `${m.objects.length} things` : m.services.length === 1 ? '1 service' : `${m.services.length} services`} /></ListItemButton>)}</List>
        </Box>
        <Box component="main" sx={{ flex: 1, minWidth: 0, px: { xs: 2, sm: 3 }, py: 3, maxWidth: 1100 }}>
          <TextField select size="small" label="Module" value={at.mod} onChange={(e) => to(at.way, e.target.value)} slotProps={{ select: { native: true } }} sx={{ display: { xs: 'block', md: 'none' }, mb: 2 }}>{mods.map((m) => <option key={m.name} value={m.name}>{m.title}</option>)}</TextField>
          <ModulePage key={at.mod} m={D.modules[at.mod]} way={at.way} go={go} shown={o} />
        </Box>
        {wide && o && <Paper ref={panelRef} square variant="outlined" component="aside" aria-label="Beside the module" sx={{ width: 420, flexShrink: 0, position: 'sticky', top: 0, height: '100vh', overflowY: 'auto', borderWidth: '0 0 0 1px' }}>{panel}</Paper>}
      </Box>
      {!wide && <Drawer anchor="bottom" open={!!o} onClose={() => to(at.way, at.mod)} slotProps={{ paper: { ref: panelRef, sx: { height: '86vh', borderRadius: '12px 12px 0 0' } } }}>{panel}</Drawer>}
    </>
  )
}
export function App() { return <ThemeProvider theme={theme}><CssBaseline /><Sketch /></ThemeProvider> }
