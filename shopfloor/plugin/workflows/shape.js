export const meta = {
  name: 'shopfloor-shape',
  description: 'Shape several items at once: one shopfloor:item-shaper agent per item, in parallel, each with the wave brief and its own item named',
  whenToUse: 'After the session wrote each item of a wave (work idea, work quote, work shape), with args {items: [{item, says}], root, scripts, directives, quote}',
  phases: [
    { title: 'Shape', detail: 'one item-shaper per item of the wave, in parallel' },
  ],
}

const ITEMS = args.items || []
const ROOT = args.root
const SCRIPTS = args.scripts
const DIRECTIVES = args.directives || '(none given)'
// The quote (or quotes) of the person's words the wave rests on, cited in each item's lines' provenance.
const QUOTE = args.quote || '(the quotes each item note cites)'
const SHOP = `python3 ${SCRIPTS}/shop`

const REPLY = {
  type: 'object',
  properties: {
    item: { type: 'string', description: 'the item number, b<n>' },
    state: { type: 'string', enum: ['ready', 'shaped'], description: 'ready once work ready passed; else shaped' },
    lines: { type: 'string', description: 'its lines as work show b<n> prints them' },
    refusal: { type: 'string', description: 'work ready\'s refusal, when the state is shaped' },
    question: { type: 'string', description: 'at most one question for the session, never a guess' },
  },
  required: ['item', 'state'],
}

function table() {
  return ITEMS.map(i => `| \`${i.item}\` | ${i.says} |`).join('\n')
}

function brief(one) {
  return `You shape one item of a wave, as your agent definition (shopfloor:item-shaper) says.\n\n## The wave\n\nRepository: \`${ROOT}\`. Scripts: \`${SCRIPTS}\` (\`${SHOP} work ...\`, \`${SHOP} spec ...\`); the context's folders as \`${SHOP} work context paths\` prints them. The person's words: ${QUOTE}.\n\n| Item | What its lines are to say |\n|---|---|\n${table()}\n\nYour item: \`${one.item}\`. The others are shaped by other agents at the same time; read them if you need to, never change them.\n\nThe live directives, as \`${SHOP} work directives\` printed them, apply to you verbatim:\n\n${DIRECTIVES}\n\nReply with your item's number, its state (ready, or shaped with work ready's refusal), its lines as \`${SHOP} work show ${one.item}\` prints them, and at most one question.`
}

async function shape(one) {
  const r = await agent(brief(one), { label: `shape ${one.item}`, phase: 'Shape', agentType: 'shopfloor:item-shaper', schema: REPLY })
  if (!r) return { item: one.item, state: 'shaped', refusal: 'the shaper returned nothing' }
  log(`${one.item}: ${r.state}${r.question ? ` (question: ${r.question})` : ''}`)
  return r
}

if (!ITEMS.length) throw new Error('no items given: args.items is [{item, says}]')
const replies = await parallel(ITEMS.map(one => () => shape(one)))
return { items: replies, ready: replies.filter(r => r && r.state === 'ready').map(r => r.item) }
