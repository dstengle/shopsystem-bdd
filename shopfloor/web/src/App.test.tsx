import { ThemeProvider } from '@mui/material/styles'
import { act, render, screen, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import type { ReactNode } from 'react'
import { afterEach, expect, test, vi } from 'vitest'
import { App } from './App.tsx'
import { StatusChip } from './StatusChip.tsx'
import { theme } from './theme.ts'
import type { WorkPageData } from './workPageData.ts'

const DATA: WorkPageData = {
  shop: 'Kitchen',
  prioritized: [
    { name: 'i51', title: 'A rated item <to do>', status: 'ready', epics: [{ name: 'epic-30', title: 'The meal' }] },
    { name: 'i52', title: 'A shaped item', status: 'shaped', epics: [] },
  ],
  upcoming: [
    {
      epic: 'epic-30',
      title: 'The <hot> meal',
      to_deliver: [{ name: 'i8', title: 'Peel the onions', status: 'needs-input' }],
    },
  ],
  building: [
    {
      name: 'batch-14',
      title: 'The drawers',
      status: 'building',
      pull_request: null,
      items: [
        { name: 'i40', title: 'The drawer opens without a sound', status: 'in-batch' },
        { name: 'i44', title: null, status: null },
      ],
    },
    { name: 'batch-15', title: 'batch-15', status: 'in-review', pull_request: null, items: [] },
  ],
  completed: [
    { name: 'i12', title: 'Sharpen the knives', batch: 'batch-11', merge_date: '2026-02-06' },
    { name: 'i13', title: 'Wash the pans', batch: 'batch-9', merge_date: null },
  ],
  merged: [{ name: 'batch-11', title: 'The knives', merge_date: '2026-02-06' }],
}
const NOTHING: WorkPageData = { ...DATA, prioritized: [], upcoming: [], building: [], completed: [], merged: [] }

function answers(...bodies: (() => Promise<Response>)[]) {
  const asked = vi.fn<typeof fetch>()
  for (const body of bodies) asked.mockImplementationOnce(body)
  vi.stubGlobal('fetch', asked)
  return asked
}

const gives = (answer: unknown, status = 200) => () => Promise.resolve(Response.json(answer, { status }))

/** The app with `data` read, its three columns by name. */
async function shown(data: WorkPageData) {
  answers(gives(data))
  render(<App />)
  await screen.findByRole('heading', { level: 1, name: 'The work of Kitchen' })
  const column = (name: string) => within(screen.getByRole('region', { name }))
  return { left: column('Prioritized work'), middle: column('Being built'), right: column('Work completed') }
}

const Themed = ({ children }: { children: ReactNode }) => <ThemeProvider theme={theme}>{children}</ThemeProvider>

const names = (cards: HTMLElement[]) => cards.map((card) => within(card).queryAllByRole('link')[0]?.textContent)

/** What the document's style rules give `element` for `property`, by the media condition each stands under. */
function byWidth(element: Element, property: string) {
  const media = [...document.styleSheets]
    .flatMap((sheet) => [...sheet.cssRules])
    .filter((rule) => rule instanceof CSSMediaRule)
  return Object.fromEntries(
    media.flatMap((rule) =>
      [...rule.cssRules]
        .filter((inner) => inner instanceof CSSStyleRule)
        .filter((inner) => element.matches(inner.selectorText))
        .map((inner) => [rule.media.mediaText, inner.style.getPropertyValue(property)])
        .filter(([, value]) => value),
    ),
  )
}

/** A browser `width` pixels wide; gives what makes it another width. */
function browser(width: number) {
  const changes = new EventTarget()
  vi.stubGlobal('matchMedia', (media: string) => ({
    media,
    get matches() {
      const least = /\(min-width:\s*(\d+)px\)/.exec(media)
      return least !== null && width >= Number(least[1])
    },
    addEventListener: changes.addEventListener.bind(changes),
    removeEventListener: changes.removeEventListener.bind(changes),
    addListener() {},
    removeListener() {},
  }))
  return (to: number) => {
    width = to
    changes.dispatchEvent(new Event('change'))
  }
}

/** The columns' headings in the order the page is read in. */
const columnNames = () =>
  screen.getAllByRole('region').map((region) => within(region).getAllByRole('heading', { level: 2 })[0].textContent)

const columnsByWidth = (element: Element) => byWidth(element, 'grid-template-columns')

afterEach(() => vi.unstubAllGlobals())

test('the page is three columns, left to right', async () => {
  browser(1200)
  await shown(DATA)
  const regions = within(screen.getByRole('main')).getAllByRole('region')
  expect(regions.map((region) => within(region).getAllByRole('heading', { level: 2 })[0].textContent)).toEqual([
    'Prioritized work',
    'Being built',
    'Work completed',
  ])
  expect(document.title).toBe('The work of Kitchen')
  const grid = regions[0].parentElement!
  expect(regions.map((region) => region.parentElement)).toEqual([grid, grid, grid])
  expect(getComputedStyle(grid).display).toBe('grid')
  expect(columnsByWidth(grid)).toEqual({
    '(min-width: 0px)': 'minmax(0px, 1fr)',
    '(min-width: 1200px)': 'repeat(3, minmax(0px, 1fr))',
  })
})

test('under the width of three columns Being built comes first, for the keyboard too', async () => {
  browser(1199)
  await shown(DATA)
  expect(columnNames()).toEqual(['Being built', 'Prioritized work', 'Work completed'])
  for (const region of screen.getAllByRole('region')) expect(byWidth(region, 'order')).toEqual({})
  const links = within(screen.getByRole('main')).getAllByRole('link')
  links[0].focus()
  const reached = [document.activeElement]
  for (let n = 1; n < links.length; n += 1) {
    await userEvent.tab()
    reached.push(document.activeElement)
  }
  expect(reached).toEqual(links)
  expect(names([screen.getByRole('main')])).toEqual(['batch-14'])
})

test('the columns take the order of the new width when it changes, what was unfolded kept', async () => {
  const resized = browser(1200)
  const many = Array.from({ length: 33 }, (_, n) => ({ ...DATA.prioritized[1], name: `i${n + 100}` }))
  const { left } = await shown({ ...NOTHING, prioritized: many })
  expect(columnNames()).toEqual(['Prioritized work', 'Being built', 'Work completed'])
  await userEvent.click(left.getByRole('button', { name: '3 more' }))
  act(() => resized(1199))
  expect(columnNames()).toEqual(['Being built', 'Prioritized work', 'Work completed'])
  expect(left.getAllByRole('listitem')).toHaveLength(33)
  act(() => resized(1200))
  expect(columnNames()).toEqual(['Prioritized work', 'Being built', 'Work completed'])
})

test('the chip of a prioritized item has the colour of what its status means to the person, its word kept', async () => {
  const { left, middle } = await shown(DATA)
  // the list holds no item that needs the person yet, so that chip is drawn by itself
  const alone = within(render(<StatusChip status="needs-input" byMeaning />, { wrapper: Themed }).container)
  const chip = (word: string, place = left) => place.getByText(word).parentElement!
  const chips = [chip('ready'), chip('shaped'), chip('needs-input', alone)]
  expect(chips[0]).toHaveClass('MuiChip-filled', 'MuiChip-colorReady')
  expect(chips[1]).toHaveClass('MuiChip-filled', 'MuiChip-colorWaiting')
  expect(chips[2]).toHaveClass('MuiChip-filled', 'MuiChip-colorNeedsPerson')
  expect(new Set(chips.map((each) => getComputedStyle(each).backgroundColor)).size).toBe(3)
  for (const word of ['building', 'in-review', 'in-batch']) {
    expect(chip(word, middle)).toHaveClass('MuiChip-outlined', 'MuiChip-colorPrimary')
  }
})

test('the left column gives the prioritized items, then each started epic with its items still to deliver', async () => {
  const { left } = await shown(DATA)
  const cards = left.getAllByRole('listitem')
  expect(names(cards)).toEqual(['i51', 'i52', 'i8'])
  expect(cards[0]).toHaveTextContent('i51readyA rated item <to do>')
  expect(cards[1]).toHaveTextContent('i52shapedA shaped item')
  expect(within(cards[2]).getByRole('link')).toHaveAttribute('href', '/i8')
  expect(left.getByRole('link', { name: 'i51' })).toHaveAttribute('href', '/i51')
  expect(left.getByRole('heading', { level: 2, name: 'Up next' })).toBeVisible()
  expect(left.getByRole('heading', { level: 3, name: 'epic-30 The <hot> meal' })).toBeVisible()
  expect(left.getByRole('link', { name: 'epic-30' })).toHaveAttribute('href', '/epic-30')
  expect(left.getByText('Still to deliver: 1 item')).toBeVisible()
})

test('the middle column gives each batch being built with its status and its items', async () => {
  const { middle } = await shown(DATA)
  expect(middle.getByRole('heading', { name: 'batch-14 The drawers building' })).toBeVisible()
  expect(middle.getByRole('heading', { name: 'batch-15 in-review' })).toBeVisible()
  expect(middle.getByRole('link', { name: 'batch-14' })).toHaveAttribute('href', '/batch-14')
  const [read, unread] = middle.getAllByRole('listitem')
  expect(read).toHaveTextContent('i40in-batchThe drawer opens without a sound')
  expect(within(read).getByRole('link', { name: 'i40' })).toHaveAttribute('href', '/i40')
  expect(unread).toHaveTextContent('i44no item of this name can be read')
  expect(within(unread).queryByRole('link')).toBeNull()
  expect(middle.getByText('It holds no item.')).toBeVisible()
})

test('the right column gives each item completed with its batch and merge date, then the batches merged last', async () => {
  const { right } = await shown(DATA)
  const cards = right.getAllByRole('listitem')
  expect(names(cards)).toEqual(['i12', 'i13', 'batch-11'])
  expect(cards[0]).toHaveTextContent('i12Sharpen the knivesby batch-11 merged on 2026-02-06')
  expect(within(cards[0]).getByRole('link', { name: 'batch-11' })).toHaveAttribute('href', '/batch-11')
  expect(cards[1]).toHaveTextContent(/by batch-9$/)
  expect(cards[2]).toHaveTextContent('batch-11 The knivesmerged on 2026-02-06')
  expect(right.getByRole('heading', { level: 2, name: 'Merged last' })).toBeVisible()
})

test('a column with nothing to show says so', async () => {
  const { left, middle, right } = await shown(NOTHING)
  expect(left.getByText('No item is ready or shaped.')).toBeVisible()
  expect(left.getByText('No started epic holds an item.')).toBeVisible()
  expect(middle.getByText('There is no batch being built.')).toBeVisible()
  expect(right.getByText('No item is delivered by a merged batch yet.')).toBeVisible()
  expect(right.getByText('No batch is merged yet.')).toBeVisible()
})

test('the cards past 30 are folded until asked for', async () => {
  const many = Array.from({ length: 33 }, (_, n) => ({ ...DATA.prioritized[1], name: `i${n + 100}` }))
  const { left } = await shown({ ...NOTHING, prioritized: many })
  expect(left.getAllByRole('listitem')).toHaveLength(30)
  await userEvent.click(left.getByRole('button', { name: '3 more', expanded: false }))
  expect(left.getAllByRole('listitem')).toHaveLength(33)
  await userEvent.click(left.getByRole('button', { name: 'Show fewer', expanded: true }))
  expect(left.getAllByRole('listitem')).toHaveLength(30)
})

test('while the data loads the page is busy and its columns are named', () => {
  answers(() => new Promise(() => {}))
  render(<App />)
  expect(screen.getByRole('main')).toHaveAttribute('aria-busy', 'true')
  expect(screen.getAllByRole('region')).toHaveLength(3)
  expect(screen.queryByText('There is no batch being built.')).toBeNull()
})

test.each([
  ['no answer', () => Promise.reject(new TypeError('Failed to fetch'))],
  ['a refusal', gives(DATA, 500)],
  ['an answer that is no JSON', () => Promise.resolve(new Response('<p>Not answered</p>'))],
  ['JSON that is no data object', gives({ prioritized: [] })],
])('with %s the page says the work is not read, and asks again', async (_, body) => {
  const asked = answers(body, gives(DATA))
  render(<App />)
  expect(await screen.findByRole('alert')).toHaveTextContent('work not read')
  expect(screen.queryByRole('region')).toBeNull()
  await userEvent.click(screen.getByRole('button', { name: 'Try again' }))
  expect(await screen.findByRole('link', { name: 'i51' })).toBeVisible()
  expect(screen.queryByRole('alert')).toBeNull()
  expect(asked).toHaveBeenCalledTimes(2)
})

test('the menu and the search are those of the other pages', async () => {
  await shown(DATA)
  const menu = within(screen.getAllByRole('navigation', { name: 'Shop', hidden: true })[0])
  const links = menu.getAllByRole('link', { hidden: true })
  expect(links.map((link) => [link.textContent, link.getAttribute('href')])).toEqual([
    ['Kitchen', '/'],
    ['Work', '/?work'],
    ['Product', '/'],
    ['Requirements', '/#what-it-does'],
    ['Goals', '/#started-epics'],
    ['Decisions', '/?search=decision'],
  ])
  const box = screen.getByRole('searchbox', { name: 'Search the shop' })
  expect(box).toHaveAttribute('name', 'search')
  expect(box.closest('form')).toHaveAttribute('action', '/')
  expect(box.closest('search')).toBeVisible()
})

test('where there is no room for the menu a button opens it', async () => {
  await shown(DATA)
  const before = screen.getAllByRole('navigation', { hidden: true }).length
  await userEvent.click(screen.getByLabelText('Open the menu'))
  expect(screen.getAllByRole('navigation', { hidden: true })).toHaveLength(before + 1)
})
