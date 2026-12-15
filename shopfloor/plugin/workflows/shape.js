export const meta = {
  name: 'shopfloor-shape',
  description: 'Shape several refined items at once: one shopfloor:item-shaper agent per item, in parallel, each with the wave brief and its own item named; an item with a question for the person comes back sent to refinement (work send-back)',
  whenToUse: 'After the session wrote and refined each item of a wave (work idea, work quote, work refine), with args {items: [{item, says}], root, scripts, directives, quote}',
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
    state: { type: 'string', enum: ['ready', 'shaped'], description: 'the furthest the item got: ready once work ready passed; else shaped' },
    sentBack: { type: 'boolean', description: 'true once the item was sent back to refinement with work send-back: an idea again, its question on it, never left shaped with it' },
    lines: { type: 'string', description: 'its lines as work show b<n> prints them' },
    refusal: { type: 'string', description: 'work ready\'s last refusal, when the item was sent back after one' },
    question: { type: 'string', description: 'the one question the item was sent back with (work send-back), never a guess' },
  },
  required: ['item', 'state'],
}

function table() {
  return ITEMS.map(i => `| \`${i.item}\` | ${i.says} |`).join('\n')
}

function brief(one) {
  return `You shape one refined item of a wave, as your agent definition (shopfloor:item-shaper) says: \`${SHOP} work shape\` it, then translate it into lines, adding nothing of your own. A question for the person sends it back to refinement, \`${SHOP} work send-back ${one.item} --question "<it>"\`; it is never left shaped with it.\n\n## The wave\n\nRepository: \`${ROOT}\`. Scripts: \`${SCRIPTS}\` (\`${SHOP} work ...\`, \`${SHOP} spec ...\`); the context's folders as \`${SHOP} work context paths\` prints them. The person's words: ${QUOTE}.\n\n| Item | What its lines are to say |\n|---|---|\n${table()}\n\nYour item: \`${one.item}\`. The others are shaped by other agents at the same time; read them if you need to, never change them.\n\nThe live directives, as \`${SHOP} work directives\` printed them, apply to you verbatim:\n\n${DIRECTIVES}\n\nReply with your item's number, its state (ready, or shaped with work ready's last refusal), whether you sent it back and its question, its lines as \`${SHOP} work show ${one.item}\` prints them, and at most one question.`
}

async function shape(one) {
  const r = await agent(brief(one), { label: `shape ${one.item}`, phase: 'Shape', agentType: 'shopfloor:item-shaper', schema: REPLY })
  if (!r) return { item: one.item, state: 'shaped', refusal: 'the shaper returned nothing: read its state with work show' }
  log(`${one.item}: ${r.sentBack ? `sent back (question: ${r.question})` : r.state}`)
  return r
}

if (!ITEMS.length) throw new Error('no items given: args.items is [{item, says}]')
const replies = await parallel(ITEMS.map(one => () => shape(one)))
// Each item sent back is the person's to answer: the session asks its question, refines it again (work refine) and shapes it in a later wave.
const sentBack = replies.filter(r => r && r.sentBack).map(r => ({ item: r.item, question: r.question }))
return { items: replies, ready: replies.filter(r => r && r.state === 'ready' && !r.sentBack).map(r => r.item), sentBack }
