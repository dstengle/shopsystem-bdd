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
  ['i34', 'raised by not known'],
])('the header of %s says who raised it, beside its status', (name, said) => {
  drawn(name)
  const beside = screen.getByText('in-batch').closest('.MuiStack-root')
  expect(beside).toContainElement(screen.getByText(said))
})

test('the header of an artifact that is no item says nothing of who raised it', () => {
  drawn('quote-5')
  expect(screen.queryByText(/^raised by/)).toBeNull()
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
