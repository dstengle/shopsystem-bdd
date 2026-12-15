---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-434/review-1
kind: review
batch: batch-434
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/452
head: 29d75c021d5d303778d6a207dcb7e74fe00174bd
range: d92738638cde4f782425c27f0c2a4b36e1e62342..29d75c021d5d303778d6a207dcb7e74fe00174bd
result: fix-now
---

# batch-434 review 1

## Verdict

The batch builds every requirement line of i1631. The new status, refine, send-back and the flow's `refine item`, `ask the person` and `shape item` all match their lines, and every run passed. Two findings need fixing: some behaviour has no line behind it, and three code-map rows no longer describe their files. One observation is about size.

## Findings

### f1 Minor fix now: refine moves the question to `## Answers` and the backlog lists an idea's question, and no line asks for either
- item: i1631
- where: shopfloor/plugin/scripts/backlog_moves.py:117
`refine` takes the item's `## Question` out and writes it under `## Answers`, paired with the note (lines 117-121). No line of i1631 asks for this. r165 says only "set the status of the item to `refined` and keep the item". The capability `items` has no Implementation section that gives it either.

The same goes for `backlog_view.first_line`. It now returns the question for an `idea` as well as for `needs-input` (shopfloor/plugin/scripts/backlog_view.py:64), so `shop work backlog` shows a `question: ...` entry in an idea's waiting-on column. No backlog line asks for that: r28 names only the shaping note. The epics lines r44 and r45 put the question in the flow, not in the backlog listing.

Both are observable: one is a file section written and one dropped, the other an output column. The test `test_send_back_keeps_the_question_and_refine_answers_it` asserts the `## Answers` move as if a line required it.

Fix: either write the lines on i1631 (for example, "when a session refines an idea with a question on it, the backlog service shall keep the question and the note as an answer on the item", and a backlog line for an idea's question in the listing), or take both behaviours out and keep `## Question` as `work refine` found it.

### f2 Minor fix now: three code-map rows still describe the old shaping
- item: i1631
- where: shopfloor/docs/reference/code-map.md:224
The change adds rows for `backlog_refine.py` and `backlog_handlers_refine.py`, but leaves stale three rows for files it changed. CLAUDE.md makes the map binding when placing or reviewing a Python file, and these rows now say the wrong thing:

```
| `scripts/backlog_moves.py` | ... `shop work shape` on an idea with no shaping note and no `--note` refused, naming the option; ...
| `scripts/backlog_view.py` | ... an idea with no shaping note waiting on `shop work shape --note`, ...
| `scripts/epic_flow.py` | ... each of its items that is idea, shaped or ready and its flow step (`shape item`, `ready item`, `batch item`) ...
```

The code now refuses `shape` on any item that is not `refined` and adds `refine` and `send-back` to backlog_moves. backlog_view now points to `shop work refine --note`. epic_flow names `refined` items and the steps `refine item` and `ask the person` (with the question), with those listed first.

Fix: rewrite these three rows (code-map.md lines 221, 233 and 115) to describe the files as they are now.

### f3 Minor observation: send-back without `--question` is refused, a refusal no line names
- item: i1631
- where: shopfloor/plugin/scripts/backlog_moves.py:121
`send_back` refuses a refined or shaped item when `--question` is not given, naming `question`. The lines cover sending back "with a question" (r155) and the wrong status (r156), but not a send-back without one. There is no matching line for send-back like r154 is for refine.

This is a guard on r155's precondition, like the existing refusal of an empty reason, and it is tested in `test_refine_with_no_note_and_send_back_with_no_question_are_refused`. Writing a line to match r154 would make it traceable.

### f4 Minor observation: the change is over the size limit
- item: -
- where: -
`## Size` gives 29 files, +1095 -523 changed lines against a limit of 1000. All of it is i1631, the only item. Most of it is the regenerated `features/items.feature` and `features/epics.feature` and the grammar corpus copies `grammar/corpus/spec/items.md` and `epics.md`. Those are rebuilt from the 17 lines and 10 retirements; they are not hand-written code.
