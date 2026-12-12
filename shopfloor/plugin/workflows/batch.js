export const meta = {
  name: 'shopfloor-batch',
  description: 'Drive one shopfloor batch to awaiting-merge by work batch advance, in place of a driver agent (decision 0177)',
  whenToUse: 'After shop work batch start, with args {batch, root, scripts, directives, tag}',
  phases: [
    { title: 'Advance', detail: 'a runner agent runs work batch advance --json' },
    { title: 'Build', detail: 'one batch-implementer per running task' },
    { title: 'Review', detail: 'pr-reviewer, its review concluded from its transcript' },
    { title: 'Fix', detail: 'one implementer per open finding (a correction), or the task implementer of a fix task' },
    { title: 'Judge', detail: 'a stronger agent for a step that needs a judgement' },
  ],
}

const B = args.batch
const ROOT = args.root
const SCRIPTS = args.scripts
const DIRECTIVES = args.directives || '(none given)'
const SHOP = `python3 ${SCRIPTS}/shop`
const N = B.replace('batch-', '')
// A tag unique to this run (the session passes the date and time), so a reviewer's meta description names one transcript.
const TAG = args.tag || 'run'
// The runner's model, as the settings' [agents] give it (i1224): advance names it in every step's `agent models`.
let RUNNER = 'haiku'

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

const RULES = `Work from the base checkout ${ROOT} unless told a worktree. Run \`unset GH_TOKEN\` before any git push or gh call. Never use git stash or Claude Code's memory. Run only your own scenarios and the tests your change reaches, never the whole suite: work batch done runs the tests a change reaches and work batch review the whole suite, and several agents run at once on one machine. The person's live directives apply to you:\n${DIRECTIVES}`
// Said to a correction alone: no finish follows it (batches r269), and a finish lints the task's change itself (i1464).
const LINT = `Before you reply, where [code] rules of ${ROOT}/.shop/delivery.toml holds \`layout\`, lint your change: run \`${SHOP} tools check --root <the context folder in your worktree> --base <forked_from of ${ROOT}/.shop/batches/${N}/plan.md>\`, the batch's base, not the task's lay commit, and never the base checkout.`
// Said where a fix task merges a branch: a merge that changes a feature file is refused again (batches r379, i1504).
const FEATURES = `A feature file (a path under the features folder) is never part of the merge: do not settle, edit or generate one. Merge with \`git merge --no-commit\` and, before the merge commit, run \`git checkout HEAD -- <the feature file>\` for each one the merge changed or left in conflict, so it keeps your branch's version as it stood before the merge; one your branch does not hold stays as the merge brings it. The shop writes the features again from the specification when it submits the batch.`

// A text quoted for the shell, single-quoted.
const quoted = text => `'${String(text).replace(/'/g, `'\\''`)}'`

// An implementer's reply: what it built (or repaired), or its one open question, which refuses the request.
const REPLY = {
  type: 'object',
  properties: {
    report: { type: 'string', description: 'what you built or fixed and your commits (short sha and subject)' },
    question: { type: 'string', description: 'your one open question when you cannot go on without an answer; else empty' },
  },
  required: ['report'],
}

// A commit's short or full sha, with a digit so a hex-only word ("defaced") is not one.
const COMMIT = /\b(?=[0-9a-f]*[0-9])[0-9a-f]{7,40}\b/
// A question an implementer asks in its own words (i1305): a line of its report beginning QUESTION: (with the lines
// that follow it), or a report ending in a question that names no commit; else empty.
function ownQuestion(r) {
  const said = String(typeof r === 'string' ? r : (r && r.report) || '')
  const line = said.match(/^[\s*_]*QUESTION[*_]*\s*:\s*([\s\S]+)$/m)
  if (line && line[1].trim()) return line[1].trim()
  const text = said.trim()
  return text.endsWith('?') && !COMMIT.test(text) ? text : ''
}

// A reply's open question: its question field, or the one it asks in its own words.
function question(r) {
  if (r && typeof r === 'object' && typeof r.question === 'string' && r.question.trim()) return r.question.trim()
  return ownQuestion(r)
}

// Each task whose implementer refused its build or repair with an open question: [task, question] (batches r259, r262),
// passed to the advance, so the task is parked, never built again past the question unread.
function asked(replies, tasks) {
  return tasks.map((t, k) => [t.task, question(replies[k])]).filter(([, q]) => q)
}

// The run's first request, work batch run, which resumes a building batch (batches.run, r325) and briefs one in review (r326); then the advance, each open question
// passed to it so the driver parks its task's item before any other step.
// It holds the batch by a driving run (r413-r417), named in its response, so that no other run drives the batch meanwhile.
const RUN = `work batch run ${B} --json`
let DRIVING = ''
async function advance(round, questions = [], command = '') {
  const asking = questions.map(([task, q]) => ` --question ${task} ${quoted(q)}`).join('')
  const requested = command || `work batch advance ${B} --json${asking}`
  const r = await agent(
    `Run this from ${ROOT}, with a Bash timeout of 600000 ms (it may run the whole test suite for minutes; wait for it in the foreground, never in the background):\n\nunset GH_TOKEN; ${SHOP} ${requested}\n\nIt prints one JSON object, then a line beginning "outcome:". Return that JSON object's text exactly, without the outcome line. Change nothing and run nothing else.`,
    { label: `${B} advance ${round}`, phase: 'Advance', schema: STEP, model: RUNNER, effort: 'low' })
  if (!r) throw new Error('the advance runner returned nothing')
  const printed = JSON.parse(r.json)
  if (printed.errors && printed.errors.length) log(`${B} advance ${round}: ${JSON.stringify(printed.errors)}`)
  const content = printed.content || printed
  if (content['driving run']) DRIVING = content['driving run']
  // The run refused before any step, as while another run holds the batch (r413): nothing is driven, the holder named.
  if (command && !content.instruction) throw new Error(`${B} is not run: ${JSON.stringify(printed.errors || printed)}`)
  if (content['agent models'] && content['agent models'].runner) RUNNER = content['agent models'].runner
  return content
}

function implementerBrief(step, t) {
  return `You build task ${t.task} of ${B}: item ${t.item}, branch ${t.branch}. Your brief is the batch brief at ${step['batch brief']}: read it and build your task as its step 4 and your agent definition say (its worktree, its requirement ids or chore files and check, and its acceptance command are there; \`git worktree list\`, run from ${ROOT}, prints each running task's worktree). Notes on the item may name an earlier branch to cherry-pick from. Every commit ends with \`Item: ${t.item}\`. A mismatch your own change made (a contract test such as test_adapter_cli_check failing) you fix on your task's branch before you reply done.\n\n${RULES}\n\nReply with what you built and your commits, or with one question.`
}

// implementers.build of every running task with the batch brief (batches r263): its open questions returned.
async function build(step) {
  const replies = await parallel(step.tasks.map(t => () => agent(implementerBrief(step, t), {
    label: `${B} ${t.task} ${t.item}`, phase: 'Build', agentType: 'shopfloor:batch-implementer', schema: REPLY, model: step['agent model'] })))
  return asked(replies || [], step.tasks)
}

// implementers.repair of a task whose finish was refused at most twice in a row for one reason (batches r289): its open
// question returned. At the third, advance parks the item itself, the reason its question (r290).
async function repair(step) {
  const t = step.task
  const reply = await agent(`Task ${t.task} of ${B} (item ${t.item}, branch ${t.branch}) was built, but \`work batch done\` refused it${step['refused finishes'] > 1 ? ` (${step['refused finishes']} times in a row for this reason; a third parks the item)` : ''}:\n\n${step.refused}\n\nFailed tests: ${JSON.stringify(step['failed tests'] || [])}\n\nFix what the refusal names on the task's branch, in its worktree (\`git worktree list\`, run from ${ROOT}, prints it), commits ending with \`Item: ${t.item}\`. The batch brief is ${step['batch brief'] || `.shop/worktrees/${B}-driver/brief.md under ${ROOT}`}.\n\n${RULES}\n\nReply with what you fixed and your commits, or with one question.`,
    { label: `${B} ${t.task} ${t.item} fix done`, phase: 'Build', agentType: 'shopfloor:batch-implementer', schema: REPLY, model: step['agent model'] })
  return asked([reply], [t])
}

// reviews.review of the proposed change the submit opened (batches r266), its review concluded from the reviewer's
// transcript by work batch reviewed (r267). A batch every item of which is parked advance abandons itself (r271).
// A reply refused as outside the findings form is the graph runner's to mend, in the session that gave it (reviews.mend,
// r451). A workflow agent has no next turn and no session a script can resume, so here the mend always fails and a
// fresh reviewer reads the change (r454), as it does at a second refusal in a row (r452); a third stops the run.
const OUTSIDE = 'reply outside the findings form'
async function review(step, k) {
  for (let refused = 0; ; refused += 1) {
    const concluded = await reviewOnce(step, refused ? `${k} again ${refused}` : `${k}`)
    if (concluded && concluded.saved) return log(`${B} review ${k}: ${concluded.note || 'concluded'}`)
    const why = `${(concluded && concluded.note) || 'no reply of the runner'}`
    if (refused >= 2 || !why.includes(OUTSIDE)) throw new Error(`the review was not concluded: ${why}`)
    log(`${B} review ${k}: ${why}; a fresh reviewer reads the change`)
  }
}

async function reviewOnce(step, k) {
  const brief = `${step['review folder']}/brief.md`
  const name = `${B} review ${k} ${TAG}`
  const reply = await agent(brief, { label: name, phase: 'Review', agentType: 'shopfloor:pr-reviewer', model: step['agent model'] })
  if (!reply) throw new Error('the reviewer returned nothing')
  // A subagent may not write a findings file (the harness refuses report files), and a workflow agent's prompt is
  // wrapped, so the reviewer's transcript is found by its meta file and the review concluded from it:
  // work batch reviewed --reply <transcript>. This script writes no findings file.
  const find = `python3 -c "import glob,json,os,sys; ms=sorted(glob.glob(os.path.expanduser('~/.claude/projects/*/*/subagents/workflows/*/agent-*.meta.json')),key=os.path.getmtime,reverse=True); hits=[m for m in ms if (lambda d: d.get('agentType')=='shopfloor:pr-reviewer' and d.get('description')==sys.argv[1])(json.load(open(m)))]; print(hits[0][:-len('.meta.json')]+'.jsonl' if hits else '')" '${name}'`
  return agent(
    `A pr-reviewer just reviewed ${B}. Its transcript is found by its meta file: the newest agent-*.meta.json under ~/.claude/projects/*/*/subagents/workflows/*/ whose agentType is "shopfloor:pr-reviewer" and whose description is exactly "${name}"; the transcript is the .jsonl of the same name. Run exactly this to print its path:\n\n${find}\n\nIf it prints nothing, return saved=false with the note "no reviewer transcript". Else run from ${ROOT}, with a Bash timeout of 600000 ms:\n\nunset GH_TOKEN; ${SHOP} work batch reviewed ${B} --reply <that path>\n\nReturn saved=true when it ends "outcome: done", with its last lines (the new status, any open finding) as note; else saved=false with its refusal, word for word, as note. Write no file.`,
    { label: `${B} conclude review ${k}`, phase: 'Review', schema: SAVED, model: RUNNER, effort: 'low' })
}

// implementers.correct of every review finding to fix now, once its review is concluded (batches r312): one implementer
// for each finding of `findings to fix`, the findings of one item corrected in turn (they share its worktree), the
// items' side by side; advance submits the batch again once the corrections are committed (r269); an open question
// refuses one, returned as the finding's item's, so the driver parks the item (r270).
async function fix(step) {
  const findings = (step['findings to fix'] && step['findings to fix'].length) ? step['findings to fix'] : [step['review finding']]
  const items = [...new Set(findings.map(f => f.item))]
  const replies = await parallel(items.map(item => async () => {
    const said = []
    for (const f of findings.filter(g => g.item === item)) {
      said.push([f, await agent(`A review of ${B}'s pull request left finding ${f.finding} open on item ${f.item}: "${f.title}" (${f.where}). Its full text is in the newest review record under ${ROOT}/.shop/batches/${N}/ (review-<k>.md). Fix only what the finding says, red first where a test can show it, on item ${f.item}'s task branch in its worktree (\`git worktree list\`, run from ${ROOT}, prints it). When it is not listed, or is listed as prunable, its folder is lost and its branch ${B}-${f.item} still holds its commits: make it again from ${ROOT} with \`git worktree prune\`, then \`git worktree add <its folder> ${B}-${f.item}\`, its folder ${B}-t<k> beside the batch's other worktrees (.shop/worktrees under ${ROOT} unless the settings name another), t<k> the item's task in ${ROOT}/.shop/batches/${N}/plan.md. End each commit with the two trailers as its last paragraph: git commit -m "<subject>" --trailer "Item: ${f.item}" --trailer "Finding: ${f.finding}". ${LINT}\n\n${RULES}\n\nReply with what you fixed and your commits, or with one question.`,
        { label: `${B} fix ${f.finding}`, phase: 'Fix', agentType: 'shopfloor:batch-implementer', schema: REPLY, model: step['agent model'] })])
    }
    return said
  }))
  const all = (replies || []).flat()
  return asked(all.map(([, r]) => r), all.map(([f]) => ({ task: f.item })))
}

// A fix task (i1239), fanned out over its tasks (batches r341, r342): each task's own implementer, in its worktree, merges
// the earlier task's branch that conflicts (`merge branch`, `files`, every task of the later item) or amends its kept
// change that cites no item (`kept change`, only the task whose own commit it is; with a `merge branch`, a kept change it
// holds through its merge of that branch, merged again as it now stands, r359), or fixes the failed tests; advance
// then submits once. It never runs work batch review nor the whole suite.
async function settle(step) {
  const tasks = (step.tasks && step.tasks.length) ? step.tasks : [step.task]
  return parallel(tasks.map(t => () => {
    const kept = t['kept change'] || step['kept change']
    const what = step['merge branch'] && kept
      ? `The commit ${kept} on ${t.branch} cites no item of the batch and came in through its merge of ${step['merge branch']}, whose task has repaired it since: take that merge out of ${t.branch} (a rebase of the task's own commits without it, or a reset to before it with the task's own commits applied again) and merge ${step['merge branch']} as it now stands, so ${kept} is no longer on ${t.branch}, the merge commit ending with \`Item: ${t.item}\`. ${FEATURES}`
      : step['merge branch']
      ? `Its branch conflicts with ${step['merge branch']} in ${(step.files || []).join(', ')}: merge ${step['merge branch']} into ${t.branch} and settle each file but a feature file so both items' changes hold, the merge commit ending with \`Item: ${t.item}\`. ${FEATURES}`
      : kept
      ? `The commit ${kept} on ${t.branch} cites no item of the batch: amend it (or reword it in a rebase of the task's own commits) so its message ends with the trailer \`Item: ${t.item}\` as its last paragraph.`
      : `The whole-suite run of work batch review failed on ${t.branch}: fix the failed tests ${JSON.stringify(step['failed tests'] || [])}, commits ending with \`Item: ${t.item}\`.`
    return agent(`You fix task ${t.task} of ${B} (item ${t.item}, branch ${t.branch}) in its worktree (\`git worktree list\`, run from ${ROOT}, prints it). ${what} Run only the tests your change reaches; never work batch review, never the whole suite: advance submits the batch once you are done.\n\n${RULES}\n\nReply with what you did and your commits, or with one question.`,
      { label: `${B} ${t.task} ${t.item} fix task`, phase: 'Fix', agentType: 'shopfloor:batch-implementer', model: step['agent model'] })
  }))
}

async function judge(step) {
  return agent(`You settle one step of ${B} that needs a judgement, as the building-a-batch skill (steps 5-7, under the plugin's skills/building-a-batch/SKILL.md beside ${SCRIPTS}/..) says for it. The step, as work batch advance returned it:\n\n${JSON.stringify(step, null, 2)}\n\nDo only what this step needs, with the batch's own commands run from ${ROOT} (\`${SHOP} work batch park ${B} <item> --question "<q>"\`, a merge in a task's worktree for a conflict, \`${SHOP} work batch abandon ${B}\` only when the skill says so). A question for the person goes onto its item with park, never to the person.\n\n${RULES}\n\nReply in a few lines with what you did.`,
    { label: `${B} judge ${step.instruction}`, phase: 'Judge', model: step['agent model'] })
}

// batches.end of this run's driving run once the run stops, whatever it stopped with (r416), so another may drive the batch.
async function endRun() {
  if (!DRIVING) return
  try {
    await agent(`Run this from ${ROOT}:\n\n${SHOP} work batch end ${DRIVING}\n\nReply with its last line. Change nothing and run nothing else.`,
      { label: `${B} end run`, phase: 'Advance', model: RUNNER, effort: 'low' })
  } catch (why) {
    log(`${B}: the driving run ${DRIVING} was not ended (${why}); run work batch end ${DRIVING}`)
  }
}

let round = 1, reviews = 0, same = 0, last = ''
const log_ = [], parked = []
// Each item an advance parked (an open question, or a task's finish refused a third time in a row for one reason,
// batches r290), with its question: passed on in the run's result.
const noteParks = s => { for (const t of s['steps taken'] || []) if (t.startsWith('park item: ')) parked.push(t.slice('park item: '.length)); return s }
let step = noteParks(await advance(round, [], RUN))
try {
  while (step.instruction !== 'stop') {
    const key = step.instruction + '|' + JSON.stringify(step.tasks || []) + '|' + (step.refused || '') + '|' + JSON.stringify(step['review finding'] || '')
    same = (key === last && !(step['steps taken'] || []).length) ? same + 1 : 0
    last = key
    if (same >= 2) { log(`${B}: advance returned "${step.instruction}" three times with nothing taken; stopping for the session`); break }
    log(`${B} round ${round}: ${step.instruction}${(step['steps taken'] || []).length ? ` (taken: ${step['steps taken'].join('; ')})` : ''}`)
    log_.push({ round, instruction: step.instruction, taken: step['steps taken'] || [], refused: step.refused || null })
    let questions = []
    if (step.instruction === 'build task') questions = await build(step)
    else if (step.instruction === 'finish task' && step.refused) questions = await repair(step)
    else if (step.instruction === 'review change') { reviews += 1; await review(step, reviews) }
    else if (step.instruction === 'fix finding') questions = await fix(step)
    else if (step.instruction === 'fix task' && step.task) await settle(step)
    else await judge(step)
    round += 1
    if (round > 40) { log(`${B}: 40 rounds without stop; stopping for the session`); break }
    step = noteParks(await advance(round, questions))
  }
} finally {
  await endRun()
}
// What follows a merge is the session's, never this script's (it stops at awaiting-merge): after the person merges,
// the session runs work batch merged, then rereads each started epic it names against what was delivered (decision 0185).
const AFTER_MERGE = `After the person merges the pull request: from ${ROOT}, ${SHOP} work batch merged ${B}, then ${SHOP} measure batch ${B}; then reread each started epic that work batch merged names, with each of its items still to deliver, against what was delivered: reshape (work retitle, work line), split (work split), withdraw (work withdraw) or add (work idea, then work epic join --to <epic>) its items, and report each change to the person without asking (building-a-batch, step 7).`
return { batch: B, final: step.instruction, report: step.report || null, rounds: round, reviews, log: log_, parked, afterMerge: AFTER_MERGE }
