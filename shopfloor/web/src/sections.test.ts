import { expect, test } from 'vitest'
import { blocksOf } from './markdown.ts'
import { sectionsOf } from './sections.ts'

const read = (text: string, kind = 'item') =>
  sectionsOf(blocksOf({ text, mentions: [], kind, title: 'T' }), kind).map(({ heading, count, blocks }) => [
    heading,
    count,
    blocks.length,
  ])

test('the notes are counted by line and by entry of a list, not by heading', () => {
  expect(read('first\n\n## Notes\n\none\ntwo\n### more\n- three\n- four')).toEqual([
    [null, 0, 1],
    ['Notes', 4, 4],
  ])
})

test('the requirements are counted by their ids, under a heading or in a list', () => {
  const text = '## Requirements\n\n### a\n\n#### [r1] One\nThe line.\n\n### b\n\n- [r2] two\n- [r3] three\n- no line\n\n## Answers\n\nyes'
  expect(read(text)).toEqual([
    ['Requirements', 3, 5],
    [null, 0, 2],
  ])
})

test('the text of another kind is one section', () => {
  expect(read('## Notes\n\none', 'epic')).toEqual([[null, 0, 2]])
  expect(read('')).toEqual([])
})
