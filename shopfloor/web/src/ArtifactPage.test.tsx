import { act, render, screen, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { afterEach, beforeEach, expect, test, vi } from 'vitest'
import { App } from './App.tsx'
import type { ArtifactData, Connection } from './artifactData.ts'

const joined = (connection: string, name: string, title: string, status: string | null = null): Connection => ({
  connection,
  name,
  kind: 'item',
  title,
  status,
  opens: name,
})
const REPORT = 'https://github.com/ex/ctx/issues/7'
const TEXT = '---\nid: x\n---\n\n# Oil <it>\n\n## Notes\n\n🥄 Ask quote-5.\nThen **oil** `it`.\n'
const place = (said: string) => {
  const start = Array.from(TEXT.slice(0, TEXT.indexOf(said))).length
  return { start, end: start + said.length, shown: said, opens: said }
}
const ITEM: ArtifactData = {
  shop: 'Kitchen',
  name: 'i20',
  opens: 'i20',
  kind: 'item',
  title: 'Oil <it>',
  status: 'in-batch',
  fields: [
    { name: 'size', values: [{ said: 'small', opens: null }] },
    { name: 'urgency', values: [] },
    { name: 'depends_on', values: [{ said: 'i1', opens: 'i1' }, { said: 'i2', opens: 'i2' }] },
  ],
  origins: [
    { name: 'batch-9/f1', kind: 'review finding', title: 'It squeaks', status: null, opens: null },
    { name: 'quote-11', kind: 'quote', title: 'it squeaks still', status: null, opens: 'quote-11' },
  ],
  connections: [
    joined('waits for', 'i1', 'Open the drawer', 'delivered'),
    joined('waits for', 'i2', 'Close the drawer', 'idea'),
    joined('quotes', 'quote-5', 'quietly'),
    { ...joined('reports', REPORT, REPORT), kind: 'report', opens: null },
  ],
  text: TEXT,
  mentions: [place('quote-5')],
}
const QUOTE: ArtifactData = {
  ...ITEM,
  name: 'quote-5',
  opens: 'quote-5',
  kind: 'quote',
  title: 'quietly',
  status: null,
  origins: [],
  connections: [joined('items', 'i20', 'Oil <it>', 'in-batch'), joined('epics', 'epic-6', 'A kitchen')],
  text: '# quote-5\n\n> quietly, please\n',
  mentions: [],
}
const EPIC: ArtifactData = { ...QUOTE, name: 'epic-6', opens: 'epic-6', kind: 'epic', title: 'A kitchen', connections: [] }
const HELD: Record<string, ArtifactData> = { i20: ITEM, 'quote-5': QUOTE, 'epic-6': EPIC }

/** A browser as wide as the panel beside the page needs, or not. */
const room = (wide: boolean) => {
  const listening = { addListener() {}, removeListener() {}, addEventListener() {}, removeEventListener() {} }
  vi.stubGlobal('matchMedia', (media: string) => ({ matches: wide && media.includes('width'), media, ...listening }))
}

const main = () => within(screen.getByRole('main', { hidden: true }))

async function shown(address = '/i20', title = 'Oil <it>') {
  window.history.replaceState(null, '', address)
  render(<App />)
  await screen.findByRole('heading', { level: 1, name: title, hidden: true })
}

/** The panel once it shows the thing titled `title`. */
async function panel(name: string, title: string, role = 'complementary') {
  const found = await screen.findByRole(role, { name: `Beside the page: ${name}` })
  await within(found).findByRole('heading', { level: 2, name: title })
  return within(found)
}

beforeEach(() => {
  room(true)
  vi.stubGlobal('fetch', (address: string) => {
    const name = new URL(address, 'http://localhost').searchParams.get('name') ?? ''
    return Promise.resolve(Response.json(HELD[name] ?? { refused: 'no', name }, { status: HELD[name] ? 200 : 404 }))
  })
})
afterEach(() => {
  vi.unstubAllGlobals()
  window.history.replaceState(null, '', '/')
})

test('the parts come in their order: header, origins, connections, text', async () => {
  await shown()
  expect(main().getAllByRole('heading').map((heading) => [heading.tagName, heading.textContent])).toEqual([
    ['H1', 'Oil <it>'],
    ['H2', 'Where it came from'],
    ['H2', 'Connected to'],
    ['H3', 'Waits for'],
    ['H3', 'Quotes'],
    ['H3', 'Reports'],
    ['H2', 'Notes'],
  ])
  expect(document.title).toBe('i20: Oil <it>')
  expect(main().getByText('in-batch')).toBeVisible()
  expect(main().getByText('i20', { selector: 'strong' }).parentElement).toHaveTextContent('item i20')
})

test('the header opens to all its fields and closes again', async () => {
  await shown()
  expect(main().queryByRole('table')).toBeNull()
  await userEvent.click(main().getByRole('button', { name: 'All fields', expanded: false }))
  const rows = within(main().getByRole('table', { name: 'All fields' })).getAllByRole('row')
  expect(rows.map((row) => row.textContent)).toEqual(['sizesmall', 'urgencynone', 'depends oni1, i2'])
  expect(within(rows[2]).getByRole('link', { name: 'i2' })).toHaveAttribute('href', '/i2')
  await userEvent.click(main().getByRole('button', { name: 'Hide the fields', expanded: true }))
  await vi.waitFor(() => expect(main().queryByRole('table')).toBeNull())
})

test('the chain leads from its first origin to the item', async () => {
  await shown()
  const chain = within(main().getByRole('navigation', { name: 'Where it came from' }))
  expect(chain.getAllByRole('listitem').map((each) => each.textContent)).toEqual([
    'quote quote-11 it squeaks still',
    'review finding batch-9/f1 It squeaks',
    'this item',
  ])
  expect(chain.getAllByRole('link').map((link) => link.getAttribute('href'))).toEqual(['/quote-11'])
})

test('the connections are grouped by kind, each with its name, status and title', async () => {
  await shown()
  const connected = within(main().getByRole('region', { name: 'Connected to' }))
  expect(connected.getAllByRole('listitem').map((card) => card.textContent)).toEqual([
    'i1deliveredOpen the drawer',
    'i2ideaClose the drawer',
    'quote-5quietly',
    REPORT,
  ])
  expect(connected.getByRole('link', { name: REPORT })).toHaveAttribute('href', REPORT)
})

test('the text is below, each note apart, what it names a link', async () => {
  await shown()
  const notes = [...screen.getByRole('main').querySelectorAll('p')].slice(-2)
  expect(notes.map((note) => note.textContent)).toEqual(['🥄 Ask quote-5.', 'Then oil it.'])
  expect(within(notes[0]).getByRole('link', { name: 'quote-5' })).toHaveAttribute('href', '/quote-5')
  expect(notes[1].querySelector('strong')).toHaveTextContent('oil')
  expect(notes[1].querySelector('code')).toHaveTextContent('it')
})

test('a connected thing opens beside the page, one at a time, and the address keeps it', async () => {
  await shown()
  await userEvent.click(main().getAllByRole('link', { name: 'quote-5' })[0])
  const quote = await panel('quote-5', 'quietly')
  expect(window.location.search).toBe('?beside=quote-5')
  expect(main().getByRole('heading', { level: 1, name: 'Oil <it>' })).toBeVisible()
  expect(quote.getByText('quietly, please')).toBeVisible()
  expect(quote.getByRole('button', { name: 'All fields' })).toBeVisible()
  expect(quote.getByRole('link', { name: 'Open its page' })).toHaveAttribute('href', '/quote-5')
  await userEvent.click(quote.getByRole('link', { name: 'epic-6' }))
  const epic = await panel('epic-6', 'A kitchen')
  expect(screen.getAllByRole('complementary')).toHaveLength(1)
  await userEvent.click(epic.getByRole('button', { name: 'Close the panel' }))
  expect(screen.queryByRole('complementary')).toBeNull()
  expect(window.location.href).toMatch(/\/i20$/)
})

test('the back button gives what the panel showed before', async () => {
  await shown()
  await userEvent.click(main().getAllByRole('link', { name: 'quote-5' })[0])
  await userEvent.click((await panel('quote-5', 'quietly')).getByRole('link', { name: 'epic-6' }))
  await panel('epic-6', 'A kitchen')
  act(() => window.history.back())
  await panel('quote-5', 'quietly')
  act(() => window.history.back())
  await vi.waitFor(() => expect(screen.queryByRole('complementary')).toBeNull())
})

test('a copied link opens the page with its panel', async () => {
  await shown('/i20?beside=quote-5')
  await panel('quote-5', 'quietly')
})

test('where there is no room beside the page the panel comes from the bottom', async () => {
  room(false)
  await shown('/i20?beside=quote-5')
  await panel('quote-5', 'quietly', 'dialog')
  expect(screen.queryByRole('complementary')).toBeNull()
  expect(document.querySelector('.MuiDrawer-paperAnchorBottom, .MuiDrawer-anchorBottom')).not.toBeNull()
  await userEvent.keyboard('{Escape}')
  await vi.waitFor(() => expect(screen.queryByRole('dialog')).toBeNull())
  expect(window.location.search).toBe('')
})

test('a click for a new tab is left to the browser', async () => {
  await shown()
  const link = main().getAllByRole('link', { name: 'quote-5' })[0]
  link.addEventListener('click', (event) => event.preventDefault())     // jsdom opens no page
  const user = userEvent.setup()
  await user.keyboard('{Control>}')
  await user.click(link)
  await user.keyboard('{/Control}')
  expect(window.location.search).toBe('')
})

test('a thing whose data is not given says so in the panel, and the page stays', async () => {
  await shown('/i20?beside=i99')
  expect(await screen.findByRole('alert')).toHaveTextContent('i99 not read')
  expect(main().getByRole('heading', { level: 1, name: 'Oil <it>' })).toBeVisible()
})

test('no entry of the menu is marked as the page of an item', async () => {
  await shown()
  expect(document.querySelector('[aria-current="page"]')).toBeNull()
})
