import { ThemeProvider } from '@mui/material/styles'
import { render, screen, within } from '@testing-library/react'
import { expect, test } from 'vitest'
import { ArtifactParts } from './ArtifactParts.tsx'
import { HELD } from './artifactTesting.ts'
import { BeingRead } from './BeingRead.tsx'
import { theme } from './theme.ts'
import { headed } from './words.ts'

const drawn = (name: string, inPanel = false) =>
  render(
    <ThemeProvider theme={theme}>
      <ArtifactParts data={HELD[name]} inPanel={inPanel} />
    </ThemeProvider>,
  )

test.each([false, true])('the chain is a box for each step, an arrow after each but the last (in the panel: %s)', (inPanel) => {
  drawn('i20', inPanel)
  const steps = within(screen.getByRole('navigation', { name: 'Where it came from' })).getAllByRole('listitem')
  expect(steps.map((step) => step.querySelectorAll('.MuiPaper-outlined').length)).toEqual([1, 1, 1])
  expect(steps.map((step) => step.querySelectorAll('svg').length)).toEqual([1, 1, 0])
  expect(steps.map((step) => step.querySelector('[aria-current="true"]')?.textContent)).toEqual([undefined, undefined, 'this item'])
})

test.each([
  ['batch-9', 'Oil <it> and 1 more item'],
  ['batch-10', 'Close the drawer'],
  ['batch-11', 'batch-11'],
])('%s is titled by the items of its tasks', (name, title) => {
  drawn(name)
  expect(screen.getByRole('heading', { level: 1 })).toHaveTextContent(title)
  expect(screen.getByText(name, { selector: 'strong' }).parentElement).toHaveTextContent(`batch ${name}`)
  expect(headed(HELD[name])).toEqual({ name, title })
})

test.each([
  ['i31', 'raised by human'],
  ['i32', 'raised by other bounded context'],
  ['i33', 'raised by human'],
  ['i34', 'not known who raised it'],
])('the header of %s says who raised it, beside its status', (name, said) => {
  drawn(name)
  const beside = screen.getByText('in-batch').closest('.MuiStack-root')
  expect(beside).toContainElement(screen.getByText(said))
})

test('an item whose raiser is not known says not known who raised it', () => {
  drawn('i34')
  expect(screen.getByText('not known who raised it')).toBeInTheDocument()
  expect(screen.queryByText(/^raised by/)).toBeNull()
})

test('an item with nothing in the first view of Connected to says so before More connections', () => {
  drawn('i35')
  const said = screen.getByText('It is connected to nothing but what is under More connections.')
  const more = screen.getByRole('button', { name: 'More connections (1)' })
  expect(said.compareDocumentPosition(more) & Node.DOCUMENT_POSITION_FOLLOWING).toBeTruthy()
  drawn('i20')
  expect(screen.getAllByText(/^It is connected to nothing/)).toHaveLength(1)
})

test('an item that waits on the person comes first on the page of its batch, its question never folded away', () => {
  drawn('batch-13')
  const cards = within(screen.getByRole('region', { name: 'Connected to' })).getAllByRole('link')
  expect(cards.map((link) => link.textContent)).toEqual(['i41', 'i42', 'i43', 'i44', 'i45', 'i46', 'i47'])
  expect(screen.getAllByRole('list', { name: /^Questions of/ })).toHaveLength(7)
  expect(screen.getByRole('button', { name: '1 more' })).toBeInTheDocument()
})

test('the header of an artifact that is no item says nothing of who raised it', () => {
  drawn('quote-5')
  expect(screen.queryByText(/^raised by/)).toBeNull()
})

test('an epic says how many of its items are delivered and shows them in parts, those still to deliver first', () => {
  drawn('epic-12')
  expect(screen.getByText('Delivered: 1 of 3 items')).toBeInTheDocument()
  const parts = screen.getAllByRole('heading', { level: 3 })
  expect(parts.map((part) => part.textContent)).toEqual([
    'Still to deliver (2)',
    'Delivered',
    'Refused or withdrawn (2)',
    'Quotes',
    'Items',     // one that came from it, which it does not hold
  ])
  const cards = parts.map((part) => within(part.parentElement!).getAllByRole('link').map((link) => link.textContent))
  expect(cards).toEqual([['i3', 'i5'], ['i2'], ['i1', 'i4'], ['quote-5'], ['i6']])
})

test('an epic with no item says there is none to deliver', () => {
  drawn('epic-6')
  expect(screen.getByText('It has no item to deliver.')).toBeInTheDocument()
})

test('a batch says which of its items wait on the person, each with its questions, or that none does', () => {
  drawn('batch-12')
  expect(screen.getByText('Waits on the person: i2')).toBeInTheDocument()
  const asked = within(screen.getByRole('list', { name: 'Questions of i2' })).getAllByRole('listitem')
  expect(asked.map((each) => each.textContent)).toEqual(['Which <drawer>?', 'How far?'])
  expect(screen.queryByRole('list', { name: 'Questions of i20' })).toBeNull()
  drawn('batch-9')
  expect(screen.getByText('nothing waits on the person')).toBeInTheDocument()
})

test('an artifact that holds no items says nothing of them as a whole', () => {
  drawn('quote-5')
  expect(screen.queryByText(/deliver|waits on/i)).toBeNull()
})

test('a table in the panel breaks no word and scrolls in its own place', () => {
  drawn('batch-9', true)
  const cell = screen.getByRole('cell', { name: 'building' })
  expect(getComputedStyle(cell.closest('table')!).overflowWrap).toBe('normal')
  expect(getComputedStyle(cell.closest('.MuiTableContainer-root')!).overflowX).toBe('auto')
})

test('the words of the wait say what is read, and no longer ten seconds', () => {
  render(<BeingRead what="i20" height={1} />)
  expect(screen.getByRole('status')).toHaveTextContent(/a few seconds in a large shop: every text of the shop is read/)
  expect(screen.getByRole('status')).not.toHaveTextContent('ten')
})
