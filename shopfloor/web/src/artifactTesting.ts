import type { ArtifactData, Connection } from './artifactData.ts'

const joined = (connection: string, name: string, title: string, status: string | null = null): Connection => ({
  connection,
  name,
  kind: 'item',
  title,
  status,
  opens: name,
  items: [],
  questions: [],
})
export const OILED = 'design-decision/drawers-are-oiled'
export const REPORT = 'https://github.com/ex/ctx/issues/7'
const TEXT = '---\nid: x\n---\n\n# Oil <it>\n\n## Notes\n\n🥄 Ask quote-5.\nThen **oil** `it`.\n\n## Requirements\n\n### kitchen\n\n#### [r4] A drawer is locked\nThe line.\n\n## Answers\n\nYes.\n'
const place = (said: string) => {
  const start = Array.from(TEXT.slice(0, TEXT.indexOf(said))).length
  return { start, end: start + said.length, shown: said, opens: said }
}
const ITEM: ArtifactData = {
  shop: 'Kitchen',
  name: 'i20',
  opens: 'i20',
  kind: 'item',
  title: 'Oil <it>',
  status: 'in-batch',
  provenance: 'self',
  fields: [
    { name: 'size', values: [{ said: 'small', opens: null }] },
    { name: 'urgency', values: [] },
    { name: 'depends_on', values: [{ said: 'i1', opens: 'i1' }, { said: 'i2', opens: 'i2' }] },
  ],
  origins: [
    { name: 'batch-9/f1', kind: 'review finding', title: 'It squeaks', status: null, opens: null },
    { name: 'quote-11', kind: 'quote', title: 'it squeaks still', status: null, opens: 'quote-11' },
  ],
  connections: [
    joined('waits for', 'i1', 'Open the drawer', 'delivered'),
    joined('waits for', 'i2', 'Close the drawer', 'idea'),
    joined('quotes', 'quote-5', 'quietly'),
    { ...joined('design-decisions', OILED, '0009. Drawers are oiled', 'accepted'), kind: 'design-decision' },
    { ...joined('reports', REPORT, REPORT), kind: 'report', opens: null },
    { ...joined('requirements', 'kitchen#r4', 'A drawer is locked'), kind: 'requirement' },
    joined('waited for by', 'i23', 'Close it too', 'idea'),
    { ...joined('Python files', 'utensils/spoon.py', 'utensils/spoon.py'), kind: 'Python file' },
    joined('epics', 'epic-10', 'Quiet drawers', 'started'),
    {
      ...joined('batches', 'batch-9', 'batch-9', 'building'),
      kind: 'batch',
      items: [
        { name: 'i20', title: 'Oil <it>', status: 'in-batch' },
        { name: 'i99', title: null, status: null },
      ],
    },
    joined('merged into', 'i24', 'Oil the drawer', 'idea'),
    joined('named by', 'i27', 'Look again', 'idea'),
  ],
  text: TEXT,
  mentions: [place('quote-5')],
}
const QUOTE: ArtifactData = {
  ...ITEM,
  name: 'quote-5',
  opens: 'quote-5',
  kind: 'quote',
  title: 'quietly',
  status: null,
  provenance: null,
  origins: [],
  connections: [joined('items', 'i20', 'Oil <it>', 'in-batch'), joined('epics', 'epic-6', 'A kitchen')],
  text: '# quote-5\n\n> quietly, please\n',
  mentions: [],
}
const EPIC: ArtifactData = { ...QUOTE, name: 'epic-6', opens: 'epic-6', kind: 'epic', title: 'A kitchen', connections: [] }
const DECISION: ArtifactData = {
  ...QUOTE,
  name: 'decision 0009',
  opens: OILED,
  kind: 'design-decision',
  title: '0009. Drawers are oiled',
  status: 'accepted',
  connections: [joined('batches', 'batch-9', 'batch-9'), joined('requirements', 'kitchen#r4', 'A drawer is locked')],
}
const UNKNOWN: ArtifactData = { ...ITEM, name: 'i1', opens: 'i1', title: 'Open the drawer', origins: [], connections: [] }
/** An item of the provenance worked out, `kept` the word its file has. */
const raised = (name: string, provenance: string, kept = provenance): ArtifactData => ({
  ...UNKNOWN,
  name,
  opens: name,
  title: `Raised by ${provenance}`,
  provenance,
  fields: [{ name: 'provenance', values: [{ said: kept, opens: null }] }],
})
/** A batch of two tasks, and an item that came from it, which is none of its tasks'. */
const BATCH: ArtifactData = {
  ...QUOTE,
  name: 'batch-9',
  opens: 'batch-9',
  kind: 'batch',
  title: 'batch-9',
  status: 'building',
  connections: [
    joined('items', 'i20', 'Oil <it>', 'in-batch'),
    joined('items', 'i2', 'Close the drawer', 'in-batch'),
    joined('items', 'i23', 'Close it too', 'idea'),
  ],
  text: '# batch-9\n\n## Tasks\n\n| task | item | status |\n|---|---|---|\n| t1 | i20 | building |\n| t2 | i2 | waiting |\n',
}
const BATCH_OF_ONE: ArtifactData = {
  ...BATCH,
  name: 'batch-10',
  opens: 'batch-10',
  title: 'batch-10',
  text: '| task | item |\n|---|---|\n| t1 | i2 |\n',
}
/** A batch one of whose items waits on the person. */
const BATCH_WAITING: ArtifactData = {
  ...BATCH,
  name: 'batch-12',
  opens: 'batch-12',
  title: 'batch-12',
  connections: [
    { ...joined('items', 'i2', 'Close the drawer', 'needs-input'), questions: ['Which <drawer>?', 'How far?'] },
    joined('items', 'i20', 'Oil <it>', 'in-batch'),
  ],
}
/** A batch of more items than are shown at first, all but its first waiting on the person. */
const BATCH_OF_WAITING: ArtifactData = {
  ...BATCH,
  name: 'batch-13',
  opens: 'batch-13',
  title: 'batch-13',
  connections: [
    joined('items', 'i40', 'Oil it', 'in-batch'),
    ...['i41', 'i42', 'i43', 'i44', 'i45', 'i46', 'i47'].map((name) => ({
      ...joined('items', name, `Look at ${name}`, 'needs-input'),
      questions: [`Is ${name} done?`],
    })),
  ],
}
const ASKING = '---\nid: i2\n---\n\n# Close the drawer\n\n## Notes\n\nAsk quote-5.\n\n## Question\n\n- Which <drawer>?\n- Is it 🥄 quote-5\n  or **i1**, as quote-55 says?\n'
/** The item `batch-12` waits on: its question names what its notes name too, and is written on two lines. */
const WAITING: ArtifactData = {
  ...UNKNOWN,
  name: 'i2',
  opens: 'i2',
  title: 'Close the drawer',
  status: 'needs-input',
  text: ASKING,
  mentions: [ASKING.indexOf('quote-5'), ASKING.lastIndexOf('quote-5\n'), ASKING.indexOf('i1')].map((at) => {
    const said = ASKING.startsWith('i1', at) ? 'i1' : 'quote-5'
    const start = Array.from(ASKING.slice(0, at)).length
    return { start, end: start + said.length, shown: said, opens: said }
  }),
}
/** An epic that holds items of every part, and an item that came from it, which it does not hold. */
const EPIC_OF_MANY: ArtifactData = {
  ...EPIC,
  name: 'epic-12',
  opens: 'epic-12',
  fields: [{ name: 'items', values: ['i1', 'i2', 'i3', 'i4', 'i5'].map((name) => ({ said: name, opens: name })) }],
  connections: [
    joined('quotes', 'quote-5', 'quietly'),
    joined('items', 'i1', 'Drop it', 'withdrawn'),
    joined('items', 'i2', 'Oil it', 'delivered'),
    joined('items', 'i3', 'Close it', 'idea'),
    joined('items', 'i4', 'Lock it', 'refused'),
    joined('items', 'i5', 'Open it', 'in-batch'),
    joined('items', 'i6', 'Paint it', 'delivered'),
  ],
}
/** The data of each artifact the tests of the page of an artifact ask for, by the name asked. */
export const HELD: Record<string, ArtifactData> = {
  i20: ITEM,
  i1: UNKNOWN,
  'quote-5': QUOTE,
  'epic-6': EPIC,
  [OILED]: DECISION,
  'batch-9': BATCH,
  'batch-10': BATCH_OF_ONE,
  'batch-11': { ...BATCH, name: 'batch-11', opens: 'batch-11', title: 'batch-11', connections: [] },
  'batch-12': BATCH_WAITING,
  'batch-13': BATCH_OF_WAITING,
  'batch-16': {
    ...BATCH_WAITING,
    name: 'batch-16',
    opens: 'batch-16',
    title: 'batch-16',
    connections: [
      {
        ...joined('items', 'i2', 'Close the drawer', 'needs-input'),
        questions: ['Which <drawer>?', 'Is it 🥄 quote-5 or **i1**, as quote-55 says?'],
      },
    ],
  },
  i2: WAITING,
  i35: { ...UNKNOWN, name: 'i35', opens: 'i35', connections: [joined('named by', 'i27', 'Look again', 'idea')] },
  'epic-12': EPIC_OF_MANY,
  i31: raised('i31', 'human'),
  i32: raised('i32', 'other-bounded-context'),
  i33: raised('i33', 'human', 'own'),
  i34: raised('i34', 'not-known', 'own'),
}
