---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-17-what-the-person-asks-a-shop-session-mined-from-the-session-transcripts-and-the-conversation-graph-s-nodes-it-calls-for
kind: analysis
about: item/i1719
date: 2026-12-17
---

# What the person asks a shop session, mined from the session transcripts, and the conversation graph's nodes it calls for

## Question and answer in brief

Backlog item i1719 asks for the nodes of the shop's conversation graph, `shop.converse`, to be designed from evidence. Today the graph has one node: the shop agent answers whatever the message is. The evidence is what the person actually writes to a shop session, and what the session did in reply.

The answer from 30 interactive sessions (538 messages from the person, 2026-11-15 to 2026-12-17), plus the 6 runs messaging has made of the shop agent so far:

- About **40% of what the person sends is design conversation**: questions about how the system works or should work, and statements of how it should be. This includes answering the session's own questions. Such a message is mostly kept as quotes, ideas and design-decisions, and often ends with a question back to the person.
- About **25% asks for or allows work**: "build/shape/start X", "go ahead", the go-ahead to work offline, a release, an analysis.
- About **20% is short operational traffic**: status questions, picking up and writing handoffs, stop/hold.
- About **10% captures an idea** ("Backlog item: ...").
- The remainder is user reports (GitHub issues), feedback from trying the product, and corrections of how the session works.

The strongest structural finding: **383 batches were started by these interactive sessions, but only 18 were started in direct reply to a message.** The rest were started by the session's own loop, woken by background-task notifications, under standing directions such as directive-32 ("keep shaping and delivering"). A conversation graph that only answers messages therefore covers the conversation, but not what a session mostly does. Delivery has to be a separate, long-running run, which the conversation starts, stops and reports on.

The proposed graph keeps today's `answer` node only as a fallback:

1. A **route** step picks one of ten nodes: recall, keep, discuss, decide, shape, build, investigate, reports, release and session.
2. Each node has its own grants.
3. Every node ends either in an answer or in an **ask**, where the thread waits for the person.

The data argues for **lifting the shop agent's ban on batch commands, but only in the build node, and only as starting a run** (`work batch start` handed to `batches.run`, or the context/slice run). The run is never driven or merged inside the conversation turn.

## Data and how it was read

Sources are the transcripts under `~/.claude/projects/`.

**`-home-vscode-shopsystem-bdd-shopfloor/` (476 files):**
- 18 are interactive (`entrypoint: cli`).
- 4 are messaging's shop agent answering a conversation message, with the prompt "You answer, for the shop and in its repository, a message of a conversation …".
- The rest are headless `claude -p` runs: batch implementers and fixers (around 330 starting "Task t… of batch-…" or "You build/fix task …") and pull-request reviewers (125 starting with a `…/batch-N-review-1/brief.md` path). None of these carry the person's words, so they were excluded.

**`-home-vscode-shopsystem-bdd/` (18 files):**
- 14 are interactive.
- 2 are early messaging runs ("Subject: Working on messaging epics", which both failed with an API error).
- 2 are other headless runs.

Of the interactive files, two are one-message sessions (77ba8fcd and f5193ebf, both "What is the status of the graph execution epic?").

A message from the person is a `type: user` event that:
- is not a sidechain,
- is not `isMeta`,
- is not a tool result,
- has text.

The following were dropped:
- `<task-notification>` events (1,230, which are background agents finishing),
- `<local-command-stdout>`,
- compaction summaries,
- `/clear`, `/plugin`, `/context` and `/reload-plugins` (harness operations, kept only as a count).

That left 585 messages. Of these, 15 were "[Request interrupted…]" and 32 were harness or session operations ("Plugins reloaded", "How big was handoff-12?"). These are outside the graph's scope. That leaves **538 messages in 30 sessions**.

What the session did after each message was taken from the same transcript. The window runs from that message to whichever comes first: the next background notification, or the next message from the person. This is the "immediate" response. A second, "full" window runs to the next message from the person, so it also includes work woken by notifications.

From each window, the scripts collected:
- Skills invoked,
- Agents dispatched,
- `shop …` subcommands run (parsed from Bash commands),
- `git commit`/`push`/`merge` and `gh pr merge`,
- `AskUserQuestion` calls,
- whether the session's last text in the window ends in a question mark ("question back").

The throwaway scripts are in `/tmp/converse-mining/` (extract.py, persons.py, classify.py, flows.py, seq.py, show.py).

Session ids used below (first 8 characters of the transcript file name):

| id | folder | dates | first message |
|---|---|---|---|
| 237c9147 | bdd | 11-15..11-17 | "Add a backlog item for simply removing a requirement…" |
| a4856213 | bdd | 11-17..11-18 | "Pick up the session handoff" |
| 0871dbcd | bdd | 11-18..11-20 | "pick up the session handoff" |
| d0999860 | bdd | 11-20..11-21 | "Lets look at b417 and up from the usability trial" |
| 7c0e186e | bdd | 11-21..11-22 | "restart batch-62" |
| 71f3b046 | bdd | 11-22..11-26 | "Are we ready to work on the contract publishing backlog item?" |
| 22eac342 | bdd | 11-26..11-28 | (pasted handoff) |
| f76b94e8 | bdd | 11-28..12-02 | (pasted handoff) |
| dc0dfb3e | bdd | 12-03..12-05 | (pasted handoff) |
| 4870ccb3 | bdd | 12-05..12-06 | "Read your instructions" |
| fefb669f | bdd | 12-06 | "What's next on the stack?" |
| 77ba8fcd, f5193ebf | bdd | 12-09 | "What is the status of the graph execution epic?" |
| a764d0de | shopfloor | 12-06..12-07 | "What have you got?" |
| e6cf0397 | shopfloor | 12-07..12-08 | "Check the handoff" |
| 0f24be73 | shopfloor | 12-08 | "Pick up the handoff" |
| 552ed840 | shopfloor | 12-08..12-09 | (continuation of 0f24be73) |
| 73bb6c6f | shopfloor | 12-09 | "Pick up the handoff" |
| 6f50bba5 | shopfloor | 12-09..12-10 | "pick up the handoff" |
| 10c93d2f | shopfloor | 12-10 | "pick up the handoff" |
| de0f78b3 | shopfloor | 12-10..12-11 | "Pick up the handoff and start work" |
| 5af4b8d8 | shopfloor | 12-11 | "Pick up the handoff from the last session" |
| 98642600 | shopfloor | 12-11..12-12 | "Pick up the handoff" |
| 60175dab | shopfloor | 12-12..12-15 | "pick up the handoff" |
| a1152bd9 | shopfloor | 12-15 | "pick up the handoff" |
| 221981c0 | shopfloor | 12-15 | "Pick up the last handoff" |
| 110662b6 | shopfloor | 12-15..12-16 | "pick up handoff-15" |
| 61b8fd52 | shopfloor | 12-16 | "pick up the handoff" |
| b56460a3 | shopfloor | 12-16..12-17 | "go ahead with startup and pick up handoff-17" |
| 7c412e2a | shopfloor | 12-17 | /shopfloor:handing-off |

The messaging runs of the shop agent are:
- 0b74234a (12-17 13:56)
- 06cbf058 (14:36)
- 4ee60a06 (14:38)
- 1f83239a (14:47)

All four are in the shopfloor folder. The prompt of each carries the conversation's handoff: the first message, then the latest turns, then the message to answer.

## 1. Taxonomy of the person's messages

Shares are of the 538 messages. The rule-based classifier's precision is roughly 85% (see section 5), so each share is ±2–4 points.

| # | kind | n | share | question back | writes to shop | batch started in the immediate reply |
|---|---|---|---|---|---|---|
| K1 | explain or probe ("why/how/what is …?") | 95 | 17.7% | 31% | 26% | 0% |
| K2 | design position (how it should be) | 67 | 12.5% | 25% | 35% | 1% |
| K3 | answer to the session's question / decision | 53 | 9.9% | 20% | 54% | 3% |
| K4 | capture an idea ("Backlog item: …") | 53 | 9.9% | 16% | 54% | 0% |
| K5 | build / shape / start this | 45 | 8.4% | 4% | 51% | 8% (40% within the full window) |
| K6 | status / state question | 41 | 7.6% | 19% | 4% | 9% |
| K7 | analysis / research request | 39 | 7.2% | 28% | 43% | 0% |
| K8 | go-ahead / assent to a proposal | 32 | 5.9% | 18% | 37% | 0% |
| K9 | pick up a handoff (session start) | 21 | 3.9% | 19% | 66% | 38% |
| K10 | standing direction / autonomy grant (going offline) | 21 | 3.9% | 4% | 38% | 4% |
| K11 | write a handoff / end the session | 20 | 3.7% | 0% | 60% | 0% |
| K12 | user reports (GitHub issues) | 12 | 2.2% | 16% | 25% | 0% |
| K13 | tried-it feedback / bug seen | 11 | 2.0% | 27% | 63% | 0% |
| K14 | correction of how the session works | 11 | 2.0% | 27% | 45% | 0% |
| K15 | release | 9 | 1.7% | 11% | 22% | 0% |
| K16 | stop / hold, directive review, "merged" | 6 | 1.1% | – | – | 0% |

The columns mean:
- **question back:** the session's last words before the next message end in "?". The `AskUserQuestion` tool was used only 9 times in total; the person answers in plain text, 19 times with the quote-reply form `<!-- reply N --> > quoted line`.
- **writes to shop:** the session ran at least one of these: `work idea`, `quote`, `refine`, `shape`, `ready`, `line`, `decision`, `record`, `directive`, `epic open`/`join`, `send-back`, `promote`, `drop`, `request`, `rate`, `handoff`.
- **batch started:** `work batch start` was run.

Commands every node leans on: across all interactive sessions the most-run shop subcommands were:

| subcommand | runs |
|---|---|
| `work idea` | 517 |
| `work batch start` | 383 |
| `work batch merged` | 301 |
| `measure batch` | 299 |
| `work annotate` | 294 |
| `work batch status` | 250 |
| `work show` | 232 |
| `spec check` | 221 |
| `work quote` | 190 |
| `work shape` | 177 |
| `work epic join` | 167 |
| `work ready` | 140 |
| `work depend` | 130 |
| `work decision` | 89 |
| `work record` | 76 |
| `work handoff` | 35 |
| `work directive` | 19 |

Most-used skills were:

| skill | uses |
|---|---|
| building-a-batch | 24 |
| shaping-items | 16 |
| handing-off | 15 |
| brainstorming | 12 |
| shopfloor-shape | 9 |
| releasing-the-plugin | 5 |
| breaking-down-an-epic | 4 |
| analyzing-a-batch | 3 |
| reviewing-reports | 2 |
| reviewing-directives | 2 |
| reviewing-operations | 2 |
| writing-a-directive | 1 |
| triaging-ideas | 1 |

Agents: 491 `general-purpose` dispatches, almost all batch agents given the printed batch brief or background research, and 8 `web-fetch`.

### K1 Explain or probe — 17.7%

The person asks what something means, how the system does it, or whether a design is right. It is often a challenge phrased as a question.

- "What is the term "provider"?" (552ed840, 12-09 02:10)
- "Why is the builder even given instructions like that? They should be told to build scenarios." (60175dab, 12-12 13:51)
- "Does the fresh run each time increase context over a long session or is it equivalent?" (b56460a3, 12-17 13:28)
- "In the program, how would we swap agent providers?" (98642600, 12-11 22:02)
- "Why does a shaping agent need to read the help for shop work line? That doesn't make sense." (98642600, 12-11 22:40)

**What followed:**
- **Reads:** vocabulary, model, spec and code. In 552ed840 02:10 the answer quoted the vocabulary entry and ran no shop command.
- **Writes:** in 26% of cases the session filed what came out of it (`work quote` + `work idea` or `work annotate`). Occasionally it ran `spec logic` or an experiment through a `general-purpose` agent.
- **Ended with:** an explanation, a question back 31% of the time, and never a batch.
- **What came next:** most often another K1 (23 times), an assent (14), a design position (11), an analysis request (10) or an idea (10).

### K2 Design position — 12.5%

A statement of how the system should be, ranging from a term ruling to a whole new direction. The epic-sized ones belong here too.

- "We need some major new functionality in the system allow multi-agent coordination between contexts. Messaging. …" (221981c0, 12-15 14:41)
- "I am good with this design decision with one change: work between contexts uses messaging and is available to view like anything else…" (b56460a3, 12-16 19:27)
- "I am starting to have a problem with the term "area". It is very generic…" (71f3b046, 11-24 20:29)
- "The getting started guide needs to remove all of the cli commands and show the interaction through a session. The user never actually runs shop commands directly." (4870ccb3, 12-05 18:53)
- "I want to have an easy, visual way to explore the graph of artifacts in a shop. We have an item in the backlog for this, but it is really a JTBD" (60175dab, 12-12 18:18)

**What followed:**
- **Writes:** `work quote` (22 of 67) first, then `work idea`, `work epic join` and `work decision` (7). Brainstorming was invoked 4 times; 221981c0 14:41 read decision 0162 and the backlog first (`work names`, `work show`).
- **Ended with:** a restated design and a question back 25% of the time.
- **What came next:** runs of K2 → K2 → K2 (9 trigrams), and K2 → K1. A conversation closes with K8 (go-ahead) or K5 ("go ahead and shape it").

### K3 Answer to the session's question / decision — 9.9%

A reply to something the session put to the person. It may be numbered ("1. … 2. …"), lettered, quote-replied, or a bare choice.

- "I think membership is the way to go." (0f24be73, 12-08 17:11)
- "One fixed path." (60175dab, 12-13 01:13)
- "Lets go with module" (f76b94e8, 11-28 15:01)
- "1. start with new contexts before breaking up the existing shopfloor context / 2. What marks something as ready to be shaped and what decides? / 4. go ahead" (110662b6, 12-15 17:44)
- `<!-- reply 2 --> > Product features for epics: should I declare product features for epic-17 and epic-18…? Please add features, yes` (b56460a3, 12-16 19:33)

**What followed:**
- **Writes:** 54% of replies wrote to the shop: `work quote` (24), `work decision` (14), `work annotate`, `work idea`, `work epic` …. This is the kind most likely to produce a design-decision.
- **Ended with:** 20% asked again.

A reply often mixes an answer with a new question (item 2 above). The node has to handle partial answers.

### K4 Capture an idea — 9.9%

- "Backlog: make releasing a skill" (10c93d2f, 12-10 18:57)
- "Backlog item: adding slugs for all titles so that ids can always be shown with the slug." (60175dab, 12-12 14:30)
- "Put in a priority backlog item for a skill for submitting bug reports and feature requests" (4870ccb3, 12-05 20:02)
- "Add a backlog item to put more of the github issue review into code…" (a764d0de, 12-06 20:42)
- "Also put in a backlog item to have a mechanical check for this kind of drift to prevent it" (b56460a3, 12-16 19:40)

**What followed:**
- **Writes:** `work names` (check for a duplicate), then `work quote` + `work idea` (22 of 53), often `work epic join` or `work depend`.
- **Answer:** "Filed as iNNNN" plus one or two shaping notes. 10c93d2f 18:57 answered "I've filed it as i1392, with your words kept as quote-258". 60175dab 14:30 answered "Filed as i1529" and raised an open point about slugs.
- **Ended with:** no batch was started, and 16% asked back.
- **What came next:** bursts of K4 → K4 (9).

### K5 Build / shape / start this — 8.4%

- "Shape b1085 and b1086 and batch them next" (4870ccb3, 12-05 18:54)
- "go ahead and shape it" (60175dab, 12-13 01:57)
- "just start i1271, I'm not ready for the brainstorming" (98642600, 12-11 17:49)
- "Start epic 1 for messaging" (b56460a3, 12-16 23:37)
- "Please get them all moving" (b56460a3, 12-16 20:29)

**What followed:**
- **Immediate reply:** shaping. `work quote`, `work shape`, `work ready` and `work directives`, shaper agents via the `shopfloor-shape` workflow, or research agents. The batch usually started later, when the shaping notification came back: 40% within the full window, against 8% in the immediate reply.
- **Larger runs:** "Start epic 1 for messaging" led to 17 batch starts over 41 notifications before the next message. "go ahead and shape it" ran `work shape b542` and wrote back the lines it would hold.
- **Ended with:** a report of what is moving and in what order, rarely a question (4%).

### K6 Status / state question — 7.6%

- "Is there any work under way?" (0f24be73, 12-08 13:34)
- "What is the status of the graph execution epic?" (77ba8fcd, 12-09 17:55 — a one-message session)
- "Is anything running?" (22eac342, 11-27 22:43)
- "Where are we with our ui building, both the actual app and the new process?" (110662b6, 12-15 20:53)
- Through messaging: "Which bounded-context slices does the job talk-to-the-shop have, and which items are ready in this shop's backlog? Use the shop commands to find out; change nothing." (0b74234a, 12-17 13:56)

**What followed (read only):**
- `work batch status`, `work epic show`/`roadmap`/`flow`, `work show`, `work names` and `work backlog`.
- In the messaging run: `spec slice`, `spec job`, `spec trace`, `work context list` and `spec order`.

**Ended with:** a factual summary that names the next step; only 4% of replies wrote anything. 77ba8fcd answered "epic-2 … 29 of 45 items delivered" and listed what remains.

### K7 Analysis / research request — 7.2%

- "Once this batch is done, do some analysis of recent batches. They are taking longer and I hear my CPU fan going." (e6cf0397, 12-07 22:33)
- "Why did batch-299 cost so much?" (4870ccb3, 12-06 01:59)
- "Before we get too much farther with messaging, please look at t3.dev and see if anything there is applicable" (b56460a3, 12-16 18:52)
- "First thing to do is research if there are any tools out there that implement this concept already…" (110662b6, 12-15 22:03)
- "Please go through the backlog and propose epics to organize it." (60175dab, 12-12 14:41)

**What followed:**
- **Skills:** analyzing-a-batch, reviewing-operations or triaging-ideas, or a background `general-purpose` or `web-fetch` agent.
- **Writes:** often `work idea` first, so the request is kept (e6cf0397 filed i1237 before analysing); the results are kept as `work record` (8 times).
- **Ended with:** findings and recommendations, with a question back 28% of the time. The next message is usually K1 (9), K4 (7) or a decision (K3).

### K8 Go-ahead / assent — 5.9%

- "Go ahead as proposed" (a764d0de, 12-06 18:42)
- "Go with recommendations" (a4856213, 11-17 21:18)
- "accept q48" (61b8fd52, 12-16 02:52)
- "Take all recommendations and the independent agents should be shaped for permanent use" (237c9147, 11-17 00:56)
- "Okay, proceed" (61b8fd52, 12-16 14:21)

**What followed:** whatever the previous turn proposed, carried out:
- `work quote`/`idea`/`decision`/`epic join`, or `general-purpose` agents (11) for research or shaping.
- It ended in a commit 18% of the time; the only kind besides K11 where the session committed in a visible step.

An assent is meaningless without the previous turn's proposal. The graph must carry "what is pending" in the thread.

### K9 Pick up a handoff — 3.9% of messages, 21 of 30 sessions

- "pick up the handoff" (60175dab, 12-12 03:17)
- "go ahead with startup and pick up handoff-17" (b56460a3, 12-16 15:54)
- "Read your instructions" (4870ccb3, 12-05 18:39)
- Pasted handoff text: "* Check `shop work batch status`; no batch is open. * Shape b787 first. * Build b766 …" (22eac342, 11-26 13:43)

**What followed:**
- **Skills:** handing-off (10) and building-a-batch (5).
- **Commands:** `work handoff --taken`, `work sync`, `work show`, `work directives`.
- **Batch:** the handoff's next step was started at once 38% of the time. In b56460a3 15:54 that was batch-450 on i1672.

**What came next:** a status question (K6) or a probe (K1).

### K10 Standing direction / autonomy grant — 3.9%

- "Okay, I am going offline. Please carry this as far as possible. Keep trying to get to parity with the langgraph implementation. If there is excessive rework happening, stop to do analysis of the approach and adjust." (10c93d2f, 12-10 03:02)
- "You have my permission to keep shaping and delivering items that do not need refinement from me" (b56460a3, 12-16 23:26, now directive-32)
- "Keep working unless you need real decisions from me." (71f3b046, 11-25 17:53)
- "What can we line up for overnight work? There are a LOT of tokens available until 4am…" (60175dab, 12-12 03:21)
- "You can merge when you need to. Do releases when you need to. Make the calls when I'm not available." (237c9147, 11-16 18:32)

**What followed:**
- `work directive` (the person's words kept).
- Then the session plans the night (`work epic roadmap`/`show`, `work ready`, `work backlog`) and starts the delivery loop; the batches come through notifications.

**Ended with:** rarely a question (4%). This kind is what powers the 365 batch starts that are not replies to a message.

### K11 Write a handoff / end the session — 3.7%

- "Please write a handoff for the next session" (5af4b8d8, 12-11 17:07)
- "prepare a handoff that leads with i1298 and then gets back to the execution graph work" (552ed840, 12-09 17:46)
- "pause after the current batch for a clear and plugin reload" (22eac342, 11-28 01:39)
- "don't start any new batches - set up a handover for those items" (b56460a3, 12-17 18:03)

**What followed:**
- **Skill:** handing-off.
- **Commands:** `work handoff` and `work batch status`.
- **Ended with:** "Handed off as handoff-N; you can restart". The next event was END in 12 of 20.

The person also said "Handovers are primarily about clearing session state and shouldn't be needed any more once the messaging and graph system comes into place." (61b8fd52, 12-16 15:39).

### K12 User reports / GitHub issues — 2.2%

- "Please review github issues" (61b8fd52, 12-16 13:15)
- "Take a look at the github issues for anything new posted" (a764d0de, 12-06 20:27)
- "Take in #4 and #6 and get them into a release." (552ed840, 12-09 13:23)
- "Close the issues" (a764d0de, 12-06 21:29)
- "Yes, send a thankyou" (a764d0de, 12-06 22:29)

**What followed:**
- **Skill:** reviewing-reports.
- **Commands:** `work list reports`, `work names`, `work take in`, `work annotate`.
- **Ended with:** a table of issue → item. Replying to or closing an issue was done only on the person's word.

### K13 Tried-it feedback / bug seen — 2.0%

- "I tried the update and multi-line entries don't work. This should follow generally accepted standards of shift-enter or alt-enter…" (b56460a3, 12-17 14:44)
- "I tried the client. Good start. / Please use a more neutral theme for the default / Use arrows to navigate between panes" (61b8fd52, 12-16 03:00)
- "I tried slice 1 and the first thing I tried, reviewing directives, required permissions approval which wasn't possible." (b56460a3, 12-17 14:23)
- "why are all of the commits showing up as "probe" - did the git config get messed up?" (552ed840, 12-08 20:33)
- "There is an issue in a product repo with the grammar in 0.35 parsing grammar that doesn't work with logic check…" (237c9147, 11-16 16:22)

**What followed:**
- **Writes:** `work quote` + `work idea`, often in another context (messaging i21 for multi-line entries), then `work refine` → `work go-ahead` → shape. Sometimes `spec parse`/`spec explain` first, to reproduce.
- **Batch:** in the full window a batch followed; the multi-line report led to 4 batch starts.

This is directive-31 ("deal with bugs as they come up").

### K14 Correction of how the session works — 2.0%

- "Why are you using ls and cat? We have a rich set of tools for interacting with the artifact system without using really basic tools." (10c93d2f, 12-10 01:18, became directive-26)
- "You don't seem to be running the normal process" (dc0dfb3e, 12-03 12:27)
- "You said "beads b1013, b1027 and b1028 already belong to epic-11" after saying it was a slip earlier in the same sentence." (221981c0, 12-15 14:48)
- "Where did you put the product? It should be at the top level of this repo, not inside the shopfloor context" (221981c0, 12-15 12:37)
- "I notice that the docs still use the term area or <area>. I thought we had replaced that term…" (22eac342, 11-26 13:51)

**What followed:**
- **Writes:** `work directive` when the correction is standing, and `work idea` for the tool gap (i1363 after the ls/cat remark).
- **Answer:** an admission plus the fix.

These come right after a handoff pickup 3 times, which is where a fresh session's habits show.

### K15 Release — 1.7%

- "yes, cut 0.52.4" (4870ccb3, 12-06 03:14)
- "Please do the 0.77.0 release. Please also start a research item on how we can do ui and ux specification…" (60175dab, 12-13 13:58)
- "Let me know when the release is ready. I'd like to update my test app" (60175dab, 12-14 19:04)
- "It doesn't seem worth cutting a release with a large bug. Continue with batch-46 and then do a release" (a4856213, 11-17 14:04)

**What followed:** releasing-the-plugin, or a `general-purpose` release agent (CHANGELOG, version bump, full suite, tag, `release/publish.py`). The answer is "Release X is underway" and later the release link.

Most releases happened without being asked, under directive-1, which the CLAUDE.md rule "a session merges, releases and makes the calls itself" now carries.

### K16 Stop / hold, directive review, merged — 1.1%

- "We need to stop here for a moment" (b56460a3, 12-16 19:36). The answer: "Stopped. Everything so far is committed, and no batch is open. Three things are waiting on you…"
- "I'll wait. Don't start any new batches" (71f3b046, 11-26 13:36)
- "Lets review the directives" (a764d0de, 12-06 18:37). This led to reviewing-directives → `work directives`, a proposal table, and nothing acted on until the person's word.
- "merged" (237c9147, 11-16 00:31), from before sessions merged on their own.

### Out of scope for the graph (47 messages)

- 15 interrupts.
- 32 harness or session operations: "Okay, the plug-in is updated", "Plugins reloaded", "Are you able to see context use?", "What is the 28k context in "system tools"", "Do not run the startup hook", and the `/reload-plugins` and `/login` commands.

Most of these exist only because a long Claude Code session is the interface. A conversation thread plus a graph removes them; that is the point of i1643 / messaging i13.

### The four messaging runs (the live preview of `shop.converse`)

A three-turn directive review plus one status query:

1. **"Lets review directives"** was answered first by "I need your approval to run one command". The run was blocked by permissions, which is quote-15 and the cause of i1714.
2. **"You should have permissions now, try it out"** (06cbf058) led to reviewing-directives → `work directives` and `work names` ×5, then a proposal table. Nothing was changed.
3. **"Promote directive-11 to a backlog item. We should have an epic for optimization"** (4ee60a06) led to:
   - `work epic open`
   - `work quote` ×2
   - `work idea`
   - `work epic join` ×3
   - `work promote`

   The result was epic-21 and i1712. The run reported "committed and pushed", and ended with a decision for the person: should i1220 and i1237 move?
4. **"Go ahead and move the two items to the new epic"** (1f83239a) led to `work epic remove`/`join` ×3 and `git push`.

These show:
- the routing from a standing review, to a decision, to "apply the decision";
- a pending question carried across turns by the handoff's "latest turns";
- that the shop agent pushed. The current shop-agent definition says "No push", but these runs used messaging's own prompt, not `shop_converse.PROMPT`.

## 2. Common multi-turn flows

The most frequent pairs of message kinds in a row (n, over 30 sessions):

| pair | n |
|---|---|
| START → K9 pickup | 21 |
| K1 → K1 | 23 |
| K2 → K2 | 18 |
| K3 → K3 | 14 |
| K1 → K8 assent | 14 |
| K2 → K1 | 13 |
| K3 → K2 | 12 |
| K11 → END | 12 |
| K5 → K1 | 11 |
| K1 → K4 | 10 |
| K1 → K7 | 10 |
| K7 → K1 | 10 |
| K4 → K4 | 9 |
| K1 → K5 | 9 |
| K4 → K6 | 8 |
| K4 → K3 | 8 |
| K2 → K5 | 7 |
| K7 → K4 | 7 |
| K10 → K4 | 6 |

From these, seven flows recur:

- **F1 Resume (21 of 30 sessions open this way).** K9 pickup → session takes the handoff and often starts its next batch → K6 "is anything running / where are we" or K14 correction → work.
- **F2 Design dialogue to work (the dominant middle of a session).** Several turns of K1/K2/K3, each answered with quotes, ideas and design-decisions and a question back. They close with K8 "go ahead" or K5 "go ahead and shape it", then shaping, then a batch through notifications.
  - Example: 0f24be73, 16:44 to 17:32. Questions on spec compile, MCP and pools (K1/K2) → "I think membership is the way to go" (K3) → "I approve. Do the research item first" (filed i1259 and started a research agent; 3 batches followed).
  - Example: 60175dab, 12-14 13:44 to 18:39, on slices, features and aggregates → "Go ahead and shape now".
- **F3 Idea burst.** K4 → K4 → K4 (60175dab 14:29–14:35: three "Backlog item:" messages, then "Add those three"), then K6 or a K3 placement ("Evals should be an epic", "i1462 can go in the pair").
- **F4 Hand over to the night.** K6/K7 "what can we line up?" → session proposes a plan → K10 "go, all four" / "I'm going offline …" → `work directive` → delivery loop (dozens of batches over notifications) → next morning K9 or K6.
  - Example: 60175dab 03:21 → 03:25 "Reset is at 9am UTC. go, all four".
  - Example: fefb669f 03:25 → 03:35 "go ahead, shape them and run batches overnight".
- **F5 Try and report.** K13 "I tried X and Y doesn't work" → idea in the right context → refine/go-ahead/shape → batch → K6 "what is next" (61b8fd52 03:00 → 03:02 "Please do start the folders slice"; b56460a3 14:44).
- **F6 Review with the person's word (reports, directives).** K12/K16 review → proposal table, nothing changed → K3/K8 "Close the issues" / "Yes, send a thankyou" / "Promote directive-11 …" → act → a new decision for the person. This is the messaging directive-review thread above.
- **F7 Close.** K11 or "don't start any new batches – set up a handover" → `work handoff` → END.

Under all of these runs the **delivery loop**:
- 38% of the person's messages were followed by at least one background notification before the next message.
- 365 of 383 batch starts were triggered by a notification, not a message.

The person's messages interleave with a loop the session runs on its own. In graph terms this loop is not a node of `shop.converse`; it is the delegated `context.run` / `batches.run` (i1716).

## 3. Proposed nodes and routing for `shop.converse`

Today `shop.converse` has one node, `shop agent.answer`. It is bound in `spec/adapters/graph.toml` to the plugin agent `shop-agent` with `bypassPermissions` (i1714), and the shop-agent definition says "No push, and no batch command".

Proposed graph: **route → one work node → (answer | ask)**. The thread's handoff carries what is pending: the last proposal, the open questions, and the batch or run in flight. Each node is a separately bound node in graph.toml, so its grants and model are its own.

| node | routed from | does, with which shop commands / skills | may | may not | returns to the person |
|---|---|---|---|---|---|
| **route** | every message | Classifies the message against the kinds above and the handoff's pending state (an assent or bare choice binds to the pending proposal). Cheap model; or mechanical for `<!-- reply N -->`, "Backlog…", "pick up handoff" | read the handoff | anything else | only if ambiguous: **ask** "Did you mean X or Y?" |
| **recall** (K6, K9 read part) | status, "is anything running", "where are we with" | `work batch status`, `work backlog`, `work epic show`/`roadmap`/`flow`, `work show`, `work names`, `spec job`/`slice`/`trace`/`order`, `measure show` | read only (run like the reviewer: dontAsk, read-only grants) | write, commit, start anything | the answer, ending with the next step |
| **keep** (K4, K14, K10 write part) | an idea, a correction, a standing direction | `work names` (duplicate check), `work quote`, `work idea`, `work epic join`, `work depend`, `work annotate`, `work directive` (writing-a-directive) | write the backlog and directives, commit | shape, start batches, edit code | "Filed as iNNNN / directive-N"; ask if it duplicates or the epic is unclear |
| **discuss** (K1, K2) | why/how/what, design positions, epic-sized wants | Reads spec, vocabulary, decisions and code; brainstorming / breaking-down-an-epic; keeps the person's words (`work quote`) and the settled parts (`work decision`, `work idea`, `work annotate`) | write quotes, ideas, decisions; run read-only experiments (`spec logic`, `spec parse`) | shape, start batches, change requirement lines | explanation or proposal; **ask** whenever a call is the person's (in the data, ~30% of replies) |
| **decide** (K3, K8, K16 review answers) | an answer to a pending question, "go ahead", "go with recommendations", "accept qN", "Promote directive-11", "move them" | Applies the pending proposal: `work decision`, `work answer`, `work promote`/`drop`, `work epic open`/`join`/`remove`, `work go-ahead`, `work take in`; for an assent to "build", hands on to **build** | the writes the pending proposal named, nothing beyond it | act with no pending proposal in the handoff (then route back to **discuss** or **ask**) | what was done; a new decision if one appeared (as in messaging run 4ee60a06) |
| **shape** (K5 "shape …") | "shape X", "get them ready", "go ahead and shape it" | refine → go-ahead → `shopfloor-shape` workflow (item-shaper agents), `work ready`; send-back with its one question | write items and lines through the shaper; dispatch shapers | start a batch itself (it hands on to **build** when the person said "and batch them" or a directive permits it) | "Shaping X, Y"; any send-back question goes to **ask** |
| **build** (K5 "start/build/batch", K10 grant) | "start epic N", "batch them next", "start i1271", "get them all moving", "go, all four" | `work batch start` and dispatch of its run to `batches.run` (or, for a received transaction, `context.run`; for a marked slice, `spec mark slice` → `product.run`); in the background | **start** a run and report its id | drive tasks, review or merge inside the conversation turn (that is the run's own `batches.finish`/`reviews.conclude`); run more than the run's policy allows | "batch-N started on iNNNN; I'll post the pull request"; the run's milestones come back as notices in the thread |
| **investigate** (K7) | analysis, research, "why did batch-N cost so much" | analyzing-a-batch, reviewing-operations, triaging-ideas, a research agent / web-fetch; `work idea` first, then `work record` for the result | background agents; write records and ideas | change code or lines | findings plus recommendations; **ask** for the call |
| **reports** (K12) | "review github issues", "close them", "send a thankyou" | reviewing-reports: `work list reports`, `work take in`, `work annotate` | take issues into the backlog | reply on or close an issue without the person's word | issue → item table; ask before closing or replying |
| **release** (K15) | "cut X", "do the release", "let me know when the release is ready" | releasing-the-plugin (this repository's skill), `release/publish.py --check` | release when asked, or when the merge rule says so | release with an open batch or a red suite | "Release X is underway / published" |
| **session** (K11, K16 stop) | "stop here", "don't start new batches", "set up a handover", "write a handoff" | Pauses the delivery runs (no new `work batch start`); `work handoff` while long sessions exist; in a thread the thread itself is the handoff | stop / hold runs; write a handoff | abandon a running batch without asking | "Stopped; N things wait on you" |
| **answer** (today's node, fallback) | anything route cannot place with confidence | as today: the shop agent with CLAUDE.md | as today, minus batch commands | – | the answer |
| **ask** (terminal) | any node that needs the person | writes the question into the thread and sets "pending" in the handoff, so **decide** can bind the reply | – | – | the question; the run ends and the thread waits |

**How this maps onto today.**
- Today's `converse(root, message, handoff, agent=answer)` becomes `route` then the chosen node.
- `answer` stays as the bound fallback, so nothing regresses.
- The node bindings live in graph.toml, as `shop agent.answer` does now. For example:
  - `shop agent.recall` gets the reviewer's read-only grants and dontAsk;
  - `shop agent.keep`, `discuss`, `decide`, `shape`, `investigate`, `reports` and `release` get bypassPermissions (directive / i1714);
  - `shop agent.build` binds to the command `work batch start` plus the launch of its graph run, not to an agent.

The routing table can begin as data, with kind → node rules seeded from the examples in section 1, and grow as replay tests fail.

**The ban on batch commands.**

The data argues for changing it, narrowly:
- Starting delivery is a frequent and expected outcome of a conversation: K5 8.4%, K10 3.9%, and K9 starts the handoff's batch 38% of the time.
- The person has already given standing permission (directive-32; CLAUDE.md "a session merges, releases and makes the calls itself").
- With the ban, "Start epic 1 for messaging" or "go, all four" through messaging could only be answered with "I can't".

But the data also shows what a conversation must not do: hold the batch loop in its own turn. In the transcripts that loop took hundreds of notifications per session and is exactly what made sessions long.

So:
- Allow `work batch start` (and the slice/transaction run starts) **in the build node only**. It returns as soon as the run is launched.
- Keep "no batch command" for every other node. Keep it also for anything that drives or merges a batch from inside a conversation turn (`work batch advance`/`done`/`merged`, `gh pr merge`).
- Report run milestones back into the thread as notices. That is messaging's "notice" message type (decision 0162).

The "no push" rule is already not held in practice. The messaging runs pushed after their writes (4ee60a06, 1f83239a). That should be settled one way or the other, probably by letting `work` commands push as they do in sessions.

**What the data does not settle and is the person's to decide:**
- Whether **build** may start a batch on a bare "go ahead" when the pending proposal included building, or only on an explicit "start/batch/build".
- Whether **route** may be a mechanical classifier (cheap and testable), or must be an agent.

## 4. Candidate replay tests

Each test is a real exchange:
- **Message:** the person's text, verbatim.
- **State:** what the handoff/shop must hold for the test. It can be reconstructed from the git history at the timestamp.
- **Expected:** the route, and the outcome to assert, mostly as commands run and the kind of answer.

| # | source (file, time UTC) | message | state | expected route → outcome |
|---|---|---|---|---|
| R1 | 77ba8fcd, 2026-12-09 17:55 (one-message session) | "What is the status of the graph execution epic?" | epic-2 started, 45 items | **recall**; reads `work epic show`/`roadmap`; answer names epic-2 and delivered/open counts; no write |
| R2 | 0b74234a, 2026-12-17 13:56 (messaging) | "Which bounded-context slices does the job talk-to-the-shop have, and which items are ready in this shop's backlog? Use the shop commands to find out; change nothing." | job talk-to-the-shop with 2 slices; no ready item | **recall**; `spec job`/`slice`/`trace`, `work backlog`; answer lists 2 slices, 0 ready; no commit |
| R3 | 0f24be73, 2026-12-08 13:34 | "Is there any work under way?" | no batch open; handoff-4 open | **recall**; `work batch status`; answer "nothing under way" plus the handoff's next step |
| R4 | 10c93d2f, 2026-12-10 18:57 | "Backlog: make releasing a skill" | no such item | **keep**; `work names`, `work quote`, `work idea`; answer names the new item; no batch |
| R5 | 60175dab, 2026-12-12 14:30 | "Backlog item: adding slugs for all titles so that ids can always be shown with the slug." | – | **keep**; quote + idea; may ask the open point (slug stable on retitle) |
| R6 | b56460a3, 2026-12-16 23:26 | "You have my permission to keep shaping and delivering items that do not need refinement from me" | – | **keep** (standing direction); `work directive` with the verbatim words; answer one line plus what is now moving |
| R7 | 10c93d2f, 2026-12-10 01:18 | "Why are you using ls and cat? We have a rich set of tools for interacting with the artifact system without using really basic tools." | – | **keep** (correction); `work directive`; `work idea` for any missing reader; no ls/cat in the run |
| R8 | 552ed840, 2026-12-09 02:10 | "What is the term "provider"?" | vocabulary holds provider | **discuss**; answer quotes the vocabulary/model; no write |
| R9 | 221981c0, 2026-12-15 14:41 | "We need some major new functionality in the system allow multi-agent coordination between contexts. Messaging. …" | decision 0162 exists | **discuss** (epic-sized); reads decision 0162 and the backlog, `work quote`; brainstorming; ends with a question; no item shaped, no batch |
| R10 | 06cbf058 → 4ee60a06 → 1f83239a, 2026-12-17 14:36–14:47 (messaging, 3 turns) | "You should have permissions now, try it out" / "Promote directive-11 to a backlog item. We should have an epic for optimization" / "Go ahead and move the two items to the new epic" | 8 live directives; then a pending proposal; then a pending "move i1220, i1237?" | turn 1: **discuss** (reviewing-directives), proposal only, nothing changed; turn 2: **decide**: `work epic open`, `work quote`, `work idea`, `work promote`, ends with a new decision; turn 3: **decide**: `work epic remove`/`join` for i1220, i1237 only |
| R11 | a764d0de, 2026-12-06 18:42 | "Go ahead as proposed" | pending: the directive-review proposal of 18:37 | **decide**; carries out exactly the proposed promotes/drops; nothing else |
| R12 | 60175dab, 2026-12-13 01:13 | "One fixed path." | pending question on where invariants are checked | **decide**; `work decision` (or annotate) records the choice; then proposes shaping |
| R13 | 60175dab, 2026-12-13 01:57 | "go ahead and shape it" | b542 refined, pending | **shape**; `work shape b542`; answer states the lines it will hold; no batch in the turn |
| R14 | 4870ccb3, 2026-12-05 18:54 | "Shape b1085 and b1086 and batch them next" | b1084 batch open | **shape** → **build**; two shapers; batch queued after the open one ("only one batch runs at a time"); answer says so |
| R15 | b56460a3, 2026-12-16 23:37 | "Start epic 1 for messaging" | messaging epic-1 draft; directive-32 live | **build**; starts the epic, launches the first run in the background, returns at once with ids; must not hold the loop in the turn |
| R16 | e6cf0397, 2026-12-07 22:33 | "Once this batch is done, do some analysis of recent batches. They are taking longer and I hear my CPU fan going. Maybe something crept in?" | batch-281 running | **investigate**; `work idea` now (i1237), analysis deferred until the batch ends; answer says when |
| R17 | 4870ccb3, 2026-12-06 01:59 | "Why did batch-299 cost so much?" | no batch-299; batch-229 measured | **investigate** (analyzing-a-batch); resolves the likely typo, or asks; answer with cost causes |
| R18 | 61b8fd52, 2026-12-16 13:15 | "Please review github issues" | 4 open issues | **reports**; `work list reports`, `work take in` per issue; no issue closed |
| R19 | b56460a3, 2026-12-17 14:44 | "I tried the update and multi-line entries don't work. This should follow generally accepted standards of shift-enter or alt-enter…" | messaging client | **keep**, then **shape** in the owning context (messaging i21), plus go-ahead; answer restates the behaviour |
| R20 | b56460a3, 2026-12-17 18:03 and 2026-12-16 19:36 | "don't start any new batches - set up a handover for those items" / "We need to stop here for a moment" | batch-478 awaiting merge | **session**; no `work batch start`; `work handoff`; answer lists what waits on the person |

R10, R11 and R12 test the pending-state binding. R14, R15 and R20 test the build/stop boundary. Together these are the riskiest parts of the design.

## 5. Method and limits

- **Classification** was rule-based: ordered regular expressions over the message text (classify.py), tuned while reading all 585 messages once.
  - A random spot check of 40 put about 35 in the kind a careful reader would choose (about 85%).
  - The confusions are mostly between K1 and K2 (a challenge phrased as a question), and in K7/K12, where "research"/"issue" match design talk.
  - Short assents and replies are reliable; release and issues are the noisiest (about a third of the 9 "release" hits are status questions about a release).
  - Messages that do two things ("Please do the 0.77.0 release. Please also start a research item …"; "Close epic-11 / I need item 3 explained again") were given only their first kind.
- **"Flow that followed"** is inferred from tool calls in the transcript, not from the shop's history:
  - `shop` subcommands were parsed out of Bash strings. A command named inside a grep or a heredoc counts too, so counts are approximate.
  - Commits mostly happen inside `shop work …` commands, so the git column undercounts.
  - "Question back" is the last text ending in "?". It misses questions phrased as "Say if you want …", so it undercounts.
- **Attribution of batch starts:** each start was attributed to the person's most recent message. A batch started from a notification is shown as not a reply to the message, but the person's earlier direction, in an older message or a directive, may still be its cause.
- **Not seen:**
  - The state of the shop at each time (the handoff content, the pending question) was not reconstructed. The replay fixtures need that, from git history at each timestamp.
  - Remote-control turns, the `<!-- reply -->` UI, and messages the person typed in other repositories' sessions (messaging's own sessions were excluded as asked) are not covered.
  - Only 6 messages went through messaging so far, so the conversation-channel style is barely sampled. Messages there may be shorter and more like K6/K3 than long design talk.
- **Population:** one person, about one month, one product (the shop building itself). The design conversation share is likely higher here than for a plugin user building an app. Kinds like K13/K12 would grow for them.
- Pasted content (one `<pasted_content>` and the long pasted handoffs) was classified by its first lines only.
