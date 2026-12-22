import type { ArtifactData, Connection } from './artifactData.ts'

/** What a thing is called: a decision by its number and by its title without it, any other thing by its name and title. */
export function called({ kind, name, title }: { kind: string; name: string; title: string }) {
  const numbered = kind === 'design-decision' ? /^(\d+)\. (.+)$/s.exec(title) : null
  return numbered ? { name: `decision ${numbered[1]}`, title: numbered[2] } : { name, title }
}

/** What the page of an artifact is headed by: as `called`, but a batch, whose title is its name, by the items of its tasks. */
export function headed(data: ArtifactData) {
  const said = called(data)
  if (data.kind !== 'batch') return said
  // an item that came from the batch is connected to it by the same word: those of its tasks are in its table of them
  const [first, ...more] = data.connections.filter(
    ({ connection, name }) => connection === 'items' && new RegExp(`^\\| *t\\d+ *\\| *${name} *\\|`, 'm').test(data.text),
  )
  if (!first) return said
  const others = more.length === 1 ? 'and 1 more item' : `and ${more.length} more items`
  return { name: said.name, title: more.length > 0 ? `${first.title} ${others}` : first.title }
}

const PROVENANCES = ['human', 'self', 'other-bounded-context', 'product', 'not-known']

/** Who raised an item, by its provenance; null for another artifact, and where its file keeps a word of an earlier release. */
export function raisedBy({ kind, fields }: Pick<ArtifactData, 'kind' | 'fields'>) {
  const said = fields.find(({ name }) => name === 'provenance')?.values[0]?.said
  return kind === 'item' && said && PROVENANCES.includes(said) ? `raised by ${said.replaceAll('-', ' ')}` : null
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
/** The connection kinds not shown at first, of an item and of any other artifact. */
const LATER_OF_ITEM = ['requirements', 'Python files', 'named by']
const LATER = ['named by']

export interface Group {
  heading: string
  things: Connection[]
}

/** The connections of an artifact by kind: those shown at first, and those behind `More connections`. */
export function grouped({ kind, connections }: Pick<ArtifactData, 'kind' | 'connections'>) {
  const words = kind === 'item' ? OF_ITEM : new Map<string, string>()
  const later = kind === 'item' ? LATER_OF_ITEM : LATER
  const held = new Map<string, Connection[]>([...words.keys()].map((each) => [each, []]))
  for (const each of connections) held.set(each.connection, [...(held.get(each.connection) ?? []), each])
  const groups = (kinds: string[]): Group[] =>
    kinds.flatMap((each) => {
      const things = held.get(each) ?? []
      const heading = words.get(each) ?? each[0].toUpperCase() + each.slice(1)
      return things.length > 0 ? [{ heading, things }] : []
    })
  return { first: groups([...held.keys()].filter((each) => !later.includes(each))), more: groups(later) }
}
