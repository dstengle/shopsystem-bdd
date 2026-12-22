import type { Block, Inline } from './markdown.ts'

/** A run of an artifact's blocks; one with a `heading` is closed at first, `count` how many things it holds. */
export interface Section {
  heading: string | null
  count: number
  blocks: Block[]
}

const wordsOf = (held: Inline[]): string =>
  held
    .map((piece) => {
      if (piece.is === 'words') return piece.text
      return piece.is === 'mention' ? piece.mention.shown : wordsOf(piece.held)
    })
    .join('')

/** Whether a block opens with the id of a requirement, `[r4]`. */
const isRequirement = (block?: Block) =>
  (block?.is === 'heading' || block?.is === 'paragraph') && /^\[r\d+\]/.test(wordsOf(block.held))

const total = (counts: number[]) => counts.reduce((sum, each) => sum + each, 0)

/** The sections of an item that are closed at first, each with how what it holds is counted. */
const COUNTED = new Map<string, (block: Block) => number>([
  ['Notes', (block) => (block.is === 'heading' ? 0 : block.is === 'list' ? block.entries.length : 1)],
  [
    'Requirements',
    (block) =>
      block.is === 'list' ? block.entries.filter(({ blocks }) => isRequirement(blocks[0])).length : Number(isRequirement(block)),
  ],
])

/** The blocks of an artifact in sections: of an item its notes and its requirements apart, of any other one whole. */
export function sectionsOf(blocks: Block[], kind: string): Section[] {
  const out: Section[] = [{ heading: null, count: 0, blocks: [] }]
  for (const block of blocks) {
    const heading = kind === 'item' && block.is === 'heading' && block.level <= 2 ? wordsOf(block.held).trim() : null
    if (heading !== null && COUNTED.has(heading)) {
      out.push({ heading, count: 0, blocks: [] })
      continue
    }
    if (heading !== null && out.at(-1)!.heading !== null) out.push({ heading: null, count: 0, blocks: [] })
    out.at(-1)!.blocks.push(block)
  }
  return out
    .filter((section) => section.heading !== null || section.blocks.length > 0)
    .map((section) => {
      const counted = COUNTED.get(section.heading ?? '')
      return counted ? { ...section, count: total(section.blocks.map(counted)) } : section
    })
}
