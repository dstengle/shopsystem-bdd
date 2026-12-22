---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-22-how-much-the-decisions-weigh-on-an-implementer-s-effort-batches-505-to-543
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-22
---

# How much the decisions weigh on an implementer's effort, batches 505 to 543

Research for i1854, asked for in quote-450: what of the decisions an agent of a batch reads, what that costs, how often it changed what was built, and how often it went wrong. It only read: no batch was run.

## The answer

The decisions cost an implementer almost nothing, about 1% of a build's cost and no measurable time. What is wrong is that they hardly reach the implementer. The list it is told to read has outgrown the 30,000 characters the harness shows of a command's output, so it sees about 7 of 105 summaries unless it searches the saved rest. The decisions that did reach the code were mostly ones the item itself named. The reviewer is where the text weighs: the list is three quarters of its brief and about a tenth of a review's cost.

**Recommendation:** the item names the decisions that bear on it, and the brief gives those. No agent is handed the whole list. A decision that must always hold gets a check.

## What was read

The node runs' logs of the 38 batches from 505 to 543 (541 has none) name 191 agent sessions, all of whose transcripts are here: 68 builds, 53 repairs, 17 corrections, 50 reviews (5 went on to mend their findings file) and 3 settlers. Together they cost $197.

A text's cost is estimated as its tokens written to the cache once and read again on every later turn. The rates are fitted from the costs the runs reported, and 2.43 characters make a token, measured on the review briefs. Take the dollar figures as good to about a quarter.

## What each agent sees, and what it costs

| agent | sessions | cost | what it gets of the decisions | cost of that | share |
|---|---|---|---|---|---|
| build | 68 | $136.91 | told to list the judgement decisions and read those that bear | $1.63 | 1.2% |
| repair | 53 | $15.27 | nothing by its prompt; a few searches | about 0 | about 0 |
| correct | 17 | $8.15 | nothing | 0 | 0 |
| review | 50 | $36.00 | every summary, in its brief | $3.71 | 10% |
| settle | 3 | $1.05 | one of the three listed and read them | $0.03 | 3% |

- **Time.** No build spent a turn on decisions alone: the calls went out beside others.
- **Review.** The section of the judgement decisions is 29,100 of a brief's 38,500 characters (medians). A reviewer opened a decision's file in 2 of 50 reviews.

What the 68 builds saw:

| what the build saw | to batch 526 | after 526 |
|---|---|---|
| nothing of the decisions | 17 | 8 |
| the file names only (a `grep -l`) | 9 | 0 |
| the first 2,000 characters of the list, about 7 decisions | 1 | 11 |
| the same, then a search of the saved list by words | 0 | 18 |
| only a decision it read by name | 0 | 4 |

`shop spec list decisions` came with i1782 in batch 526. It prints 33,400 characters, and all 30 lists a build asked for in full came back cut, as did a settler's. Given whole to every build, the list would cost about $0.13 a build, 6.5% of its cost.

## Did a decision change what was built?

Eight of 68 builds read the whole text of a decision.

- **Six of the eight were named by the item** (batches 528 t2, 539 t2 and t3, 540 t1, 542 t2, 543 t2). In four of the six the code or a commit cites the decision. They are the front-end decisions 0224, 0231, 0232 and 0233, and 0229.
- **Two were found by the agent itself** (0179 in 525 t1, 0193 in 539 t1). What was built agrees with both, but the items' lines asked for the same.
- **Three builds were refused a read** because they gave the decision's name without the long id before it (528 t4, 530 t3, 539 t2). Only 539 t2 tried again. In 530 t3 the decision was the one its item rests on, and it was never read.
- Five builds first tried `list decisions --tier judgement`, which does not exist.

The transcripts cannot show a decision that an agent followed without saying so, so these counts are a floor.

## Did a decision go wrong?

- **Findings.** The reviews hold 113 findings, 17 of them to be fixed. Three of the 17 cite a decision, and their corrections and second reviews cost about $1.50:
  - 507 f1, 0082: a feature file edited by hand. No line asked for it either, so it was a finding without the decision.
  - 525 f1, 0156 and 0178: a refusal that leaves as a crash. That build had seen the file names of both.
  - 542 f1, 0224: the only test of the three columns side by side was dropped, by a build whose item named 0224.
- **Observations.** Three more cite a decision (517, and 534 f4 and f5). In 534 the settler was granted python3 and git against 0201, whose summary that build had been shown. The reviewer's advice was to change the decision, since practice had moved past it.
- **Questions.** One build stopped where a decision was in the way: i1848 in batch 539, on npm. The tool's grants had already refused npm. The settler then cited 0201, and the item was parked and built in 540. The two sessions cost $0.61, and the stop was right: it led to 0232.
- **Repairs.** None of the 53 was caused by a decision misread. Ten were for a layout path in the code ($3.54, 9 minutes), a rule that began as decision 0168 and that the implementer's definition spells out in full. Its check caught every one before review.
- I found no agent that followed a superseded decision.

So a rule in front of the agent does not make it hold: the layout rule was told in full and broken ten times, and 0156, 0201 and 0224 were broken by builds that had seen them named. A check held each time.

## Which decisions an implementer could need

I classed the 105 judgement decisions in force by their summaries. This is one reading, not a measurement.

| kind | count | who needs it |
|---|---|---|
| how lines, the model and the product are written | 43 | whoever shapes an item |
| how the shop, its sessions, batches and releases work | 35 | the session, most of it already in CLAUDE.md or the skills |
| how code, commands, pages and adapters are made | 27 | an implementer, when the item touches that part |

Of the 27, about five could bear on any task: 0097 (no compatibility path), 0156 (exit codes), 0179 (a query's empty answer), the plugin's dependencies, and the retired word program. Each judgement decision a finding cited as broken is among the 27.

## Recommendation: who sees what, and when

1. **Shaping names them.** An item names each decision that bears on it, chosen when it is shaped, by the one agent that already reads the specification for it.
2. **The brief gives them.** The batch brief gives the task the decision text of those its item names, plus the summaries of the five or so that bear on any code. The implementer is no longer told to list them all.
3. **The reviewer gets the same**, plus the summaries of the code kind, 27 in place of 105. That takes about three quarters off the section, some $0.05 a review. The gain is less to weigh, not the money.
4. **What must always hold gets a check**, as the layout rule has. 0156 is the first candidate.
5. **Two faults to fix whatever is decided:** `list decisions` prints more than the harness shows, and `read decision` refuses a decision's short name.

For epic-24:

- **i1855 (fields).** A field is worth keeping if a tool or an agent acts on it. The one missing is who a decision is for: shaping, code or the session. With it, points 2 and 3 can be done by the tool.
- **i1856 (references to superseded decisions).** It is tidying. No harm from it showed in these batches.
- **Fewer decisions** would help whoever shapes and whoever reads the specification. It would not make builds cheaper: 1.2% is all there is to win.

## What this does not show

Builds that saw decisions cannot be compared with builds that did not: the items differ, and the runs changed model part-way through. A paired run is not worth its cost for a 1% share. The way to know is to make the change and watch the next five batches for findings that cite a decision.
