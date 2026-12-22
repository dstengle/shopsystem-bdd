import type { ArtifactData, Connection } from './artifactData.ts'

/** What a thing is called: a decision by its number and by its title without it, any other thing by its name and title. */
export function called({ kind, name, title }: { kind: string; name: string; title: string }) {
  const numbered = kind === 'design-decision' ? /^(\d+)\. (.+)$/s.exec(title) : null
  return numbered ? { name: `decision ${numbered[1]}`, title: numbered[2] } : { name, title }
}

/**
 * The items a batch's tasks build or an epic holds; none of another artifact. An item that came from it is connected to
 * it by the same word: its own are in a batch's table of tasks, or in an epic's field `items`.
 */
function itemsOf({ kind, connections, fields, text }: Pick<ArtifactData, 'kind' | 'connections' | 'fields' | 'text'>) {
  const listed = fields.find(({ name }) => name === 'items')?.values.map(({ opens }) => opens) ?? []
  const own = (name: string) =>
    kind === 'epic' ? listed.includes(name) : kind === 'batch' && new RegExp(`^\\| *t\\d+ *\\| *${name} *\\|`, 'm').test(text)
  return connections.filter(({ connection, name }) => connection === 'items' && own(name))
}

/** What the page of an artifact is headed by: as `called`, but a batch, whose title is its name, by the items of its tasks. */
export function headed(data: ArtifactData) {
  const said = called(data)
  const [first, ...more] = data.kind === 'batch' ? itemsOf(data) : []
  if (!first) return said
  const others = more.length === 1 ? 'and 1 more item' : `and ${more.length} more items`
  return { name: said.name, title: more.length > 0 ? `${first.title} ${others}` : first.title }
}

/** Who raised an item, by the provenance worked out, not the word its file keeps; null for another artifact. */
export function raisedBy({ provenance }: Pick<ArtifactData, 'provenance'>) {
  return provenance ? `raised by ${provenance.replaceAll('-', ' ')}` : null
}

/** The connection kinds of an item in the order they are shown, each with its words (decision 0236). */
const OF_ITEM = new Map([
  ['quotes', 'Your words'],
  ['design-decisions', 'Decisions it follows'],
  ['epics', 'Part of'],
  ['batches', 'Built in'],
  ['waits for', 'Waits for'],
  ['waited for by', 'Waiting for this'],
  ['merged into', 'Taken over by'],
])
/** The parts an epic's items are shown in, in their order: each heading with the statuses of its items, the first with any other. */
const LEFT = 'Still to deliver'
const DELIVERED = 'Delivered'
const DROPPED = 'Refused or withdrawn'
const OF_EPIC = new Map([LEFT, DELIVERED, DROPPED].map((part) => [part, part]))
const PART_OF = new Map([
  ['delivered', DELIVERED],
  ['refused', DROPPED],
  ['withdrawn', DROPPED],
])
const partOf = ({ status }: Connection) => PART_OF.get(status ?? '') ?? LEFT

/** What is said of the items of an epic or of a batch as a whole; null of another artifact. */
export function summed(data: ArtifactData) {
  const items = itemsOf(data)
  if (data.kind === 'epic') {
    const counted = items.filter((item) => partOf(item) !== DROPPED)
    if (counted.length === 0) return 'It has no item to deliver.'
    const delivered = counted.filter((item) => partOf(item) === DELIVERED).length
    return `Delivered: ${delivered} of ${counted.length} item${counted.length === 1 ? '' : 's'}`
  }
  if (data.kind !== 'batch') return null
  const waiting = items.filter(({ status }) => status === 'needs-input').map(({ name }) => name)
  return waiting.length > 0 ? `Waits on the person: ${waiting.join(', ')}` : 'nothing waits on the person'
}

/** The connection kinds not shown at first, of an item and of any other artifact. */
const LATER_OF_ITEM = ['requirements', 'Python files', 'named by']
const LATER = ['named by']

export interface Group {
  heading: string
  things: Connection[]
}

/** The connections of an artifact by kind: those shown at first, and those behind `More connections`. */
export function grouped(data: ArtifactData) {
  const { kind, connections } = data
  const words = kind === 'item' ? OF_ITEM : kind === 'epic' ? OF_EPIC : new Map<string, string>()
  const later = kind === 'item' ? LATER_OF_ITEM : LATER
  const parted = new Set(kind === 'epic' ? itemsOf(data) : [])
  const held = new Map<string, Connection[]>([...words.keys()].map((each) => [each, []]))
  for (const each of connections) {
    const key = parted.has(each) ? partOf(each) : each.connection
    held.set(key, [...(held.get(key) ?? []), each])
  }
  const groups = (kinds: string[]): Group[] =>
    kinds.flatMap((each) => {
      const things = held.get(each) ?? []
      const heading = words.get(each) ?? each[0].toUpperCase() + each.slice(1)
      return things.length > 0 ? [{ heading, things }] : []
    })
  return { first: groups([...held.keys()].filter((each) => !later.includes(each))), more: groups(later) }
}
