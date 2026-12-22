import type { ArtifactData, Mention } from './artifactData.ts'

/** A piece of a line: its words, or a mention, a link for what it names. */
export type Inline =
  | { is: 'words'; text: string }
  | { is: 'code' | 'bold'; held: Inline[] }
  | { is: 'mention'; mention: Mention }

/** A block of a text, in the Markdown the shop's files use; whatever else a file holds is words as it is written. */
export type Block =
  | { is: 'paragraph'; held: Inline[] }
  | { is: 'heading'; level: number; held: Inline[] }
  | { is: 'fence'; held: Inline[] }
  | { is: 'table'; rows: Inline[][][] }
  | { is: 'quoted'; blocks: Block[] }
  | { is: 'list'; ordered: boolean; entries: { value?: number; blocks: Block[] }[] }

const FENCE = /^(`{3,})/
const HEAD = /^(#{1,6}) +(.*)$/
const BULLET = /^(?:[-*]|\d+[.)]) +/
const RULE = /^\|[ :|-]+$/
const MARKED = /(`+)(.+?)\1(?!`)|\*\*(.+?)\*\*/gs
// a mention stands in the text as its number between two characters of no writing, so no mark of the text splits it
const [OPEN, CLOSE] = ['\uE000', '\uE001']
const TOKEN = new RegExp(`${OPEN}(\\d+)${CLOSE}`, 'g')

type Starts = 'fence' | 'heading' | 'quoted' | 'list' | 'table' | null

/** `text` with each mention a token; the places of the mentions are in characters, not in the units of a string. */
function tokened(text: string, mentions: Mention[]) {
  const characters = Array.from(text.replace(/[\uE000\uE001]/g, '\uFFFD'))
  const out: string[] = []
  let at = 0
  mentions.forEach(({ start, end }, n) => {
    if (start < at) return
    // a number inside a range is written after the number before it
    out.push(characters.slice(at, start).join(''), start === end ? ', ' : '', `${OPEN}${n}${CLOSE}`)
    at = end
  })
  return out.join('') + characters.slice(at).join('')
}

function starts(lines: string[], at: number): Starts {
  const line = lines[at]
  if (FENCE.test(line)) return 'fence'
  if (HEAD.test(line)) return 'heading'
  if (line.startsWith('>')) return 'quoted'
  if (BULLET.test(line)) return 'list'
  return line.startsWith('|') && RULE.test(lines[at + 1] ?? '') ? 'table' : null
}

/** The cells of a table's row; a `\|` is a `|` of its cell. */
function cells(row: string) {
  const inner = row.trim().slice(1).replace(/(?<!\\)\|\s*$/, '')
  return inner.split(/(?<!\\)\|/).map((cell) => cell.trim().replaceAll('\\|', '|'))
}

const isOrdered = (line: string) => /^\d/.test(line)

/** The blocks of a text whose mentions are `mentions`, each line under the `## Notes` of an item a note of its own. */
class Reader {
  private readonly mentions: Mention[]
  private readonly ofItem: boolean

  constructor(mentions: Mention[], ofItem: boolean) {
    this.mentions = mentions
    this.ofItem = ofItem
  }

  /** The words of a text, each token of it the mention it stands for. */
  words(text: string): Inline[] {
    return text.split(TOKEN).flatMap((piece, n): Inline[] => {
      if (n % 2) return [{ is: 'mention', mention: this.mentions[Number(piece)] }]
      return piece ? [{ is: 'words', text: piece }] : []
    })
  }

  inline(text: string): Inline[] {
    const out: Inline[] = []
    let at = 0
    for (const found of text.matchAll(MARKED)) {
      out.push(...this.words(text.slice(at, found.index)))
      out.push(found[1] ? { is: 'code', held: this.words(found[2]) } : { is: 'bold', held: this.inline(found[3]) })
      at = found.index + found[0].length
    }
    return [...out, ...this.words(text.slice(at))]
  }

  blocks(lines: string[]): Block[] {
    const out: Block[] = []
    let [at, inNotes] = [0, false]
    const run = (holds: (line: string) => boolean) => {
      const from = at
      while (at < lines.length && holds(lines[at])) at += 1
      return lines.slice(from, at)
    }
    while (at < lines.length) {
      const line = lines[at]
      const kind = starts(lines, at)
      if (!line.trim()) {
        at += 1
      } else if (kind === 'fence') {
        const mark = FENCE.exec(line)![1]
        at += 1
        const held = run((each) => !each.startsWith(mark) || /[^` ]/.test(each))
        at += 1
        out.push({ is: 'fence', held: this.words(held.join('\n')) })
      } else if (kind === 'heading') {
        const [, marks, text] = HEAD.exec(line)!
        if (marks.length <= 2) inNotes = this.ofItem && marks.length === 2 && text.trim() === 'Notes'
        out.push({ is: 'heading', level: marks.length, held: this.inline(text) })
        at += 1
      } else if (kind === 'table') {
        const [head, , ...rows] = run((each) => each.startsWith('|'))
        out.push({ is: 'table', rows: [head, ...rows].map((row) => cells(row).map((cell) => this.inline(cell))) })
      } else if (kind === 'quoted') {
        const held = run((each) => each.startsWith('>'))
        out.push({ is: 'quoted', blocks: this.blocks(held.map((each) => each.slice(1).replace(/^ /, ''))) })
      } else if (kind === 'list') {
        const { block, after } = this.list(lines, at)
        out.push(block)
        at = after
      } else {
        const from = at
        at += 1
        while (!inNotes && at < lines.length && lines[at].trim() && starts(lines, at) === null) at += 1
        out.push({ is: 'paragraph', held: this.inline(lines.slice(from, at).join('\n')) })
      }
    }
    return out
  }

  /** The list that starts at the line `from`, each entry with the indented lines under it, and the line after it. */
  private list(lines: string[], from: number): { block: Block; after: number } {
    const ordered = isOrdered(lines[from])
    const entries: { value?: number; blocks: Block[] }[] = []
    let at = from
    while (at < lines.length && starts(lines, at) === 'list' && isOrdered(lines[at]) === ordered) {
      const mark = BULLET.exec(lines[at])![0].length
      const value = ordered ? Number.parseInt(lines[at], 10) : undefined
      const entry = [lines[at].slice(mark)]
      at += 1
      while (at < lines.length && (/^(?:[ \t]|$)/.test(lines[at]) || (starts(lines, at) === null && lines[at - 1]))) {
        const indent = lines[at].length - lines[at].trimStart().length
        entry.push(indent <= mark ? lines[at].trimStart() : lines[at].slice(mark))
        at += 1
      }
      entries.push({ value, blocks: this.blocks(entry) })
    }
    return { block: { is: 'list', ordered, entries }, after: at }
  }
}

/** The places in `characters` that hold no space. */
const written = (characters: string[]) => characters.flatMap((each, at) => (each.trim() ? [at] : []))

/** The characters at `places`, each one unit of the string. */
const solid = (characters: string[], places: number[]) =>
  places.map((at) => (characters[at].length > 1 ? '\uFFFD' : characters[at])).join('')

/**
 * The pieces of each of the `questions` under the `## Question` of `item`, with the mentions its text has there; with no
 * item, or for a question its text does not hold, words alone. A question is the words of the text on one line, so the
 * two are the same but for their spaces.
 */
export function questionsOf(questions: string[], item: Pick<ArtifactData, 'text' | 'mentions'> | null): Inline[][] {
  const text = item?.text ?? ''
  const heading = /^## Question[ \t]*$/m.exec(text)
  const characters = Array.from(heading ? text.slice(heading.index + heading[0].length) : '')
  const before = Array.from(text).length - characters.length
  const places = written(characters)
  const said = solid(characters, places)
  let after = 0
  return questions.map((question) => {
    const own = Array.from(question)
    const spots = written(own)
    const asked = solid(own, spots)
    const from = said.indexOf(asked, after)
    if (!item || from < 0) return new Reader([], false).inline(tokened(question, []))
    after = from + asked.length
    const spotOf = new Map(spots.map((spot, n) => [before + places[from + n], spot]))
    const mentions = item.mentions.flatMap((mention) => {
      const last = spotOf.get(mention.end - 1)
      const start = mention.start === mention.end ? last && last + 1 : spotOf.get(mention.start)
      return last === undefined || start === undefined ? [] : [{ ...mention, start, end: last + 1 }]
    })
    return new Reader(mentions, false).inline(tokened(question, mentions))
  })
}

type Told = Pick<ArtifactData, 'text' | 'mentions' | 'kind' | 'title'>

/** The blocks of an artifact's text but for its fields and its title, which its header gives; a Python file's as it is. */
export function blocksOf({ text, mentions, kind, title }: Told): Block[] {
  if (kind === 'Python file') return [{ is: 'fence', held: [{ is: 'words', text }] }]
  const marked = tokened(text, mentions)
  const end = marked.startsWith('---\n') ? marked.indexOf('\n---', 4) : -1
  const lines = (end < 0 ? marked : marked.slice(end + 4)).split(/\r?\n/)
  const first = lines.findIndex((line) => line.trim())
  const plain = (line = '') => line.replace(TOKEN, (_, n) => mentions[Number(n)].shown)
  if (first >= 0 && plain(lines[first]) === `# ${title}`) lines.splice(first, 1)
  return new Reader(mentions, kind === 'item').blocks(lines)
}
