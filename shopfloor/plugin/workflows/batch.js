export const meta = {
  name: 'shopfloor-batch',
  description: 'Drive one shopfloor batch to awaiting-merge by work batch advance, in place of a driver agent (decision 0177)',
  whenToUse: 'After shop work batch start, with args {batch, root, scripts, directives}',
  phases: [
    { title: 'Advance', detail: 'a runner agent runs work batch advance --json' },
    { title: 'Build', detail: 'one batch-implementer per running task' },
    { title: 'Review', detail: 'pr-reviewer, its reply saved to the findings file' },
    { title: 'Fix', detail: 'one implementer per open finding' },
    { title: 'Judge', detail: 'a stronger agent for a step that needs a judgement' },
  ],
}

const B = args.batch
const ROOT = args.root
const SCRIPTS = args.scripts
const DIRECTIVES = args.directives || '(none given)'
const SHOP = `python3 ${SCRIPTS}/shop`
const N = B.replace('batch-', '')

const STEP = {
  type: 'object',
  properties: {
    json: { type: 'string', description: 'the JSON object advance printed, exactly, without the trailing outcome line' },
  },
  required: ['json'],
}
const SAVED = {
  type: 'object',
  properties: { saved: { type: 'boolean' }, bytes: { type: 'number' }, note: { type: 'string' } },
  required: ['saved'],
}

const RULES = `Work from the base checkout ${ROOT} unless told a worktree. Run \`unset GH_TOKEN\` before any git push or gh call. Never use git stash or Claude Code's memory. The person's live directives apply to you:\n${DIRECTIVES}`

async function advance(round) {
  const r = await agent(
    `Run this from ${ROOT}, with a Bash timeout of 600000 ms (it may run the whole test suite for minutes; wait for it in the foreground, never in the background):\n\nunset GH_TOKEN; ${SHOP} work batch advance ${B} --json\n\nIt prints one JSON object, then a line beginning "outcome:". Return that JSON object's text exactly, without the outcome line. Change nothing and run nothing else.`,
    { label: `${B} advance ${round}`, phase: 'Advance', schema: STEP, model: 'haiku', effort: 'low' })
  if (!r) throw new Error('the advance runner returned nothing')
  const printed = JSON.parse(r.json)
  if (printed.errors && printed.errors.length) log(`${B} advance ${round}: ${JSON.stringify(printed.errors)}`)
  return printed.content || printed
}

function implementerBrief(step, t) {
  return `You build task ${t.task} of ${B}: item ${t.item}, branch ${t.branch}. Your brief is the batch brief at ${step['batch brief']}: read it and build your task as its step 4 and your agent definition say (its worktree, its requirement ids or chore files and check, and its acceptance command are there; \`${SHOP} work batch resume ${B}\`, run from ${ROOT}, prints each running task's worktree). Notes on the item may name an earlier branch to cherry-pick from. Every commit ends with \`Item: ${t.item}\`.\n\n${RULES}\n\nReply with what you built and your commits, or with one question.`
}

async function build(step) {
  return parallel(step.tasks.map(t => () => agent(implementerBrief(step, t), {
    label: `${B} ${t.task} ${t.item}`, phase: 'Build', agentType: 'shopfloor:batch-implementer' })))
}

async function refusedTask(step) {
  const t = step.task
  return agent(`Task ${t.task} of ${B} (item ${t.item}, branch ${t.branch}) was built, but \`work batch done\` refused it:\n\n${step.refused}\n\nFailed tests: ${JSON.stringify(step['failed tests'] || [])}\n\nFix what the refusal names on the task's branch, in its worktree (\`${SHOP} work batch resume ${B}\` from ${ROOT} prints it), commits ending with \`Item: ${t.item}\`. The batch brief is ${step['batch brief'] || `.shop/worktrees/${B}-driver/brief.md under ${ROOT}`}.\n\n${RULES}\n\nReply with what you fixed and your commits, or with one question.`,
    { label: `${B} ${t.task} ${t.item} fix done`, phase: 'Build', agentType: 'shopfloor:batch-implementer' })
}

async function review(step, k) {
  const brief = `${step['review folder']}/brief.md`
  const reply = await agent(brief, { label: `${B} review ${k}`, phase: 'Review', agentType: 'shopfloor:pr-reviewer' })
  if (!reply) throw new Error('the reviewer returned nothing')
  const saved = await agent(
    `Write the text between the two markers below to the file ${step['findings file']} byte for byte, with the Write tool: no character added, removed or changed, nothing fenced or reformatted, a trailing newline only if the text ends with one. Saving is not editing. Then read the file back and compare. Return saved=true with its byte count once it matches.\n\n<<<BEGIN-REPLY>>>\n${reply}\n<<<END-REPLY>>>`,
    { label: `${B} save review ${k}`, phase: 'Review', schema: SAVED, effort: 'low' })
  if (!saved || !saved.saved) throw new Error(`the reviewer's reply was not saved: ${saved && saved.note}`)
}

async function fix(step) {
  const f = step['review finding']
  return agent(`A review of ${B}'s pull request left finding ${f.finding} open on item ${f.item}: "${f.title}" (${f.where}). Its full text is in the newest review record under ${ROOT}/.shop/batches/${N}/ (review-<k>.md). Fix only what the finding says, red first where a test can show it, on item ${f.item}'s task branch in its worktree (\`${SHOP} work batch resume ${B}\` from ${ROOT} prints it). End each commit with the two trailers as its last paragraph: git commit -m "<subject>" --trailer "Item: ${f.item}" --trailer "Finding: ${f.finding}".\n\n${RULES}\n\nReply with what you fixed and your commits.`,
    { label: `${B} fix ${f.finding}`, phase: 'Fix', agentType: 'shopfloor:batch-implementer' })
}

async function judge(step) {
  return agent(`You settle one step of ${B} that needs a judgement, as the building-a-batch skill (steps 5-7, under the plugin's skills/building-a-batch/SKILL.md beside ${SCRIPTS}/..) says for it. The step, as work batch advance returned it:\n\n${JSON.stringify(step, null, 2)}\n\nDo only what this step needs, with the batch's own commands run from ${ROOT} (\`${SHOP} work batch park ${B} <item> --question "<q>"\`, a merge in a task's worktree for a conflict, \`${SHOP} work batch abandon ${B}\` only when the skill says so). A question for the person goes onto its item with park, never to the person.\n\n${RULES}\n\nReply in a few lines with what you did.`,
    { label: `${B} judge ${step.instruction}`, phase: 'Judge' })
}

let round = 1, reviews = 0, same = 0, last = ''
let step = await advance(round)
const log_ = []
while (step.instruction !== 'stop') {
  const key = step.instruction + '|' + JSON.stringify(step.tasks || []) + '|' + (step.refused || '') + '|' + JSON.stringify(step['review finding'] || '')
  same = (key === last && !(step['steps taken'] || []).length) ? same + 1 : 0
  last = key
  if (same >= 2) { log(`${B}: advance returned "${step.instruction}" three times with nothing taken; stopping for the session`); break }
  log(`${B} round ${round}: ${step.instruction}${(step['steps taken'] || []).length ? ` (taken: ${step['steps taken'].join('; ')})` : ''}`)
  log_.push({ round, instruction: step.instruction, taken: step['steps taken'] || [], refused: step.refused || null })
  if (step.instruction === 'build task') await build(step)
  else if (step.instruction === 'finish task' && step.refused) await refusedTask(step)
  else if (step.instruction === 'review change') { reviews += 1; await review(step, reviews) }
  else if (step.instruction === 'fix finding') await fix(step)
  else await judge(step)
  round += 1
  if (round > 40) { log(`${B}: 40 rounds without stop; stopping for the session`); break }
  step = await advance(round)
}
return { batch: B, final: step.instruction, report: step.report || null, rounds: round, reviews, log: log_ }
