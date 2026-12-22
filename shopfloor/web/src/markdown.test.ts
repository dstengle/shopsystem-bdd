import { expect, test } from 'vitest'
import { blocksOf, type Block, type Inline } from './markdown.ts'

const said = (held: Inline[]): string =>
  held
    .map((piece) => {
      if (piece.is === 'words') return piece.text
      if (piece.is === 'mention') return `[${piece.mention.shown}>${piece.mention.opens}]`
      return `${piece.is}(${said(piece.held)})`
    })
    .join('')

/** A block as nested texts, to be compared. */
function plain(block: Block): unknown {
  switch (block.is) {
    case 'table':
      return block.rows.map((row) => row.map(said))
    case 'quoted':
      return ['quoted', ...block.blocks.map(plain)]
    case 'list':
      return [block.ordered ? 'ol' : 'ul', ...block.entries.map(({ value, blocks }) => [value, ...blocks.map(plain)])]
    case 'heading':
      return `h${block.level} ${said(block.held)}`
    default:
      return `${block.is === 'fence' ? 'fence ' : ''}${said(block.held)}`
  }
}

const read = (text: string, more: Partial<Parameters<typeof blocksOf>[0]> = {}) =>
  blocksOf({ text, mentions: [], kind: 'quote', title: 'T', ...more }).map(plain)

test('the Markdown the files use is read, and the rest is words', () => {
  expect(read('| a | b |\n|---|---|\n| 1 \\| 2 | `x` |')).toEqual([[['a', 'b'], ['1 | 2', 'code(x)']]])
  expect(read('- one\n  more\n\n- **two**\n  - three\n\nafter')).toEqual([
    ['ul', [undefined, 'one\nmore'], [undefined, 'bold(two)', ['ul', [undefined, 'three']]]],
    'after',
  ])
  expect(read('````text\n```\n# x\n````\n> q\n3. c')).toEqual(['fence ```\n# x', ['quoted', 'q'], ['ol', [3, 'c']]])
  expect(read('a <b>line</b>\ngoes on')).toEqual(['a <b>line</b>\ngoes on'])
})

test('the fields and the title are the header’s, another first heading is the text’s', () => {
  expect(read('---\nid: x\n---\n\n# T\n\nbody')).toEqual(['body'])
  expect(read('# quote-5\n\nbody')).toEqual(['h1 quote-5', 'body'])
})

test('each line of an item’s notes is a note, until the next section', () => {
  const text = '## Notes\n\none\ntwo\n### more\nthree\nfour\n## Requirements\na\nb'
  const notes = ['h2 Notes', 'one', 'two', 'h3 more', 'three', 'four', 'h2 Requirements', 'a\nb']
  expect(read(text, { kind: 'item' })).toEqual(notes)
  expect(read(text)).toContain('one\ntwo')
})

test('a mention is a link wherever it stands, by its place in characters', () => {
  const mention = (start: number, end: number, shown: string, opens: string) => ({ start, end, shown, opens })
  const text = '🥄 quotes 2 to 4, `i1` and **i2**\n'
  const mentions = [
    mention(2, 10, 'quotes 2', 'quote-2'),
    mention(10, 10, '3', 'quote-3'),
    mention(14, 15, '4', 'quote-4'),
    mention(18, 20, 'i1', 'i1'),
    mention(28, 30, 'i2', 'i2'),
  ]
  expect(read(text, { mentions })).toEqual([
    '🥄 [quotes 2>quote-2], [3>quote-3] to [4>quote-4], code([i1>i1]) and bold([i2>i2])',
  ])
})

test('a Python file is its text as it is', () => {
  expect(read('# not a heading\n- x', { kind: 'Python file' })).toEqual(['fence # not a heading\n- x'])
})
