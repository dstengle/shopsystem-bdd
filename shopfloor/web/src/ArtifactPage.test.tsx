import { act, render, screen, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { afterEach, beforeEach, expect, test, vi } from 'vitest'
import { App } from './App.tsx'
import { HELD, OILED, REPORT } from './artifactTesting.ts'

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
  expect(main().getAllByRole('heading', { hidden: true }).map((heading) => [heading.tagName, heading.textContent])).toEqual([
    ['H1', 'Oil <it>'],
    ['H2', 'Where it came from'],
    ['H2', 'Connected to'],
    ['H3', 'Your words'],
    ['H3', 'Decisions it follows'],
    ['H3', 'Part of'],
    ['H3', 'Built in'],
    ['H3', 'Waits for (2)'],
    ['H3', 'Waiting for this'],
    ['H3', 'Taken over by'],
    ['H3', 'Reports'],
    ['H3', 'More connections (3)'],
    ['H4', 'Requirements'],
    ['H4', 'Python files'],
    ['H4', 'Named by'],
    ['H2', 'Notes (2)'],
    ['H2', 'Requirements (1)'],
    ['H3', 'kitchen'],
    ['H4', '[r4] A drawer is locked'],
    ['H2', 'Answers'],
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

test('an item with no origin says that where it came from is not known', async () => {
  await shown('/i1', 'Open the drawer')
  expect(main().getByRole('region', { name: 'Where it came from' })).toHaveTextContent('Where it came from is not known.')
})

test('a thing that is no item says nothing of where it came from', async () => {
  await shown('/quote-5', 'quietly')
  expect(main().queryByText(/came from/)).toBeNull()
})

test('the connections are grouped by kind, each with its name, status and title', async () => {
  await shown()
  const connected = within(main().getByRole('region', { name: 'Connected to' }))
  expect(connected.getAllByRole('listitem').map((card) => card.textContent)).toEqual([
    'quote-5quietly',
    'decision 0009acceptedDrawers are oiled',
    'epic-10startedQuiet drawers',
    'batch-9buildingi20 Oil <it>i99',
    'i1deliveredOpen the drawer',
    'i2ideaClose the drawer',
    'i23ideaClose it too',
    'i24ideaOil the drawer',
    REPORT,
  ])
  expect(connected.getByRole('link', { name: REPORT })).toHaveAttribute('href', REPORT)
  expect(connected.getByRole('link', { name: 'decision 0009' })).toHaveAttribute('href', `/${OILED}`)
})

test('the requirements, the Python files and what names it come out from behind one button', async () => {
  await shown()
  expect(main().queryByRole('link', { name: 'kitchen#r4' })).toBeNull()
  await userEvent.click(main().getByRole('button', { name: 'More connections (3)', expanded: false }))
  const more = within(main().getByRole('region', { name: 'More connections (3)' }))
  expect(more.getAllByRole('link').map((link) => link.textContent)).toEqual(['kitchen#r4', 'utensils/spoon.py', 'i27'])
})

test('a decision is named by its number, and only the words of an item are an item’s', async () => {
  await shown(`/${OILED}`, 'Drawers are oiled')
  expect(document.title).toBe('decision 0009: Drawers are oiled')
  expect(main().getByText('decision 0009', { selector: 'strong' }).parentElement).toHaveTextContent(/^decision 0009$/)
  expect(main().getAllByRole('heading', { level: 3 }).map((each) => each.textContent)).toEqual(['Batches', 'Requirements'])
})

test('the notes and the requirements of an item are closed at first, each with its count', async () => {
  await shown()
  expect(main().getByRole('button', { name: 'Requirements (1)', expanded: false })).toBeVisible()
  expect(main().queryByRole('region', { name: 'Notes (2)' })).toBeNull()
  await userEvent.click(main().getByRole('button', { name: 'Notes (2)', expanded: false }))
  expect(main().getByRole('region', { name: 'Notes (2)' })).toHaveTextContent('Ask quote-5')
  expect(main().getByText('Yes.')).toBeVisible()
})

test('while the data is read the page says so, and that the first page takes longer', async () => {
  vi.stubGlobal('fetch', () => new Promise(() => {}))
  window.history.replaceState(null, '', '/i20')
  render(<App />)
  expect(await screen.findByRole('status')).toHaveTextContent(/^Reading i20.*first page.*takes longer/)
})

test('the text is below, each note apart, what it names a link', async () => {
  await shown()
  await userEvent.click(main().getByRole('button', { name: 'Notes (2)' }))
  const notes = [...main().getByRole('region', { name: 'Notes (2)' }).querySelectorAll('p')]
  expect(notes.map((note) => note.textContent)).toEqual(['🥄 Ask quote-5.', 'Then oil it.'])
  expect(within(notes[0]).getByRole('link', { name: 'quote-5' })).toHaveAttribute('href', '/quote-5')
  expect(notes[1].querySelector('strong')).toHaveTextContent('oil')
  expect(notes[1].querySelector('code')).toHaveTextContent('it')
})

test('what a question names is a link on the page of a batch', async () => {
  await shown('/batch-16', 'Close the drawer')
  const [plain, asked] = within(main().getByRole('list', { name: 'Questions of i2' })).getAllByRole('listitem')
  await within(asked).findByRole('link', { name: 'quote-5' })
  expect(within(asked).getAllByRole('link').map((link) => link.getAttribute('href'))).toEqual(['/quote-5', '/i1'])
  expect(asked).toHaveTextContent('Is it 🥄 quote-5 or i1, as quote-55 says?')
  expect(plain).toHaveTextContent('Which <drawer>?')
  await userEvent.click(within(asked).getByRole('link', { name: 'quote-5' }))
  await panel('quote-5', 'quietly')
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
