---
id: review/missingmass.io/shopsystem/evals/batch-5/review-1
kind: review
batch: batch-5
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/469
head: e5abe45e5f883b3ed650c9a6b5a8a9962382d7a5
range: a0e1dd8410e77c0654a7d5dd34dd877c11e25d66..e5abe45e5f883b3ed650c9a6b5a8a9962382d7a5
result: fix-now
---

# batch-5 review 1

## Verdict

The batch builds r8, r9 and r11 of i3: run.py runs `work batch run` through each arm's shop program in every attempt's checkout. It keeps the cost, tokens, sessions and duration from the run log's node runs. It refuses and names the toolchain when the shop program refuses for want of it. It also brings in behaviour that no line of the batch asks for, including the budget accounting that belongs to i6's r10. Two findings to fix, and three observations.

## Findings

### f1 Important fix now: an agent's node run with no cost is counted at the task's budget, which is i6's r10, not i3's
- item: i3
- where: scripts/run_log.py:83
`figures` counts a node run that has a session and no cost at the task's whole budget:

```
cost = sum(budget if c is None and e.get("session") else c or 0.0 for c, e in zip(costs, entries))
```

This is the behaviour of evaluations#r10 ("a killed agent is counted at its whole budget… shall keep the budget in the attempt"). The split of 2026-12-16 moved that line to i6 (`.shop/backlog/i6.md`). No line of this batch asks for it, and the capability gives no Implementation section that does. The test `test_an_agent_that_tells_no_cost_is_counted_at_its_budget_and_its_tokens_are_unknown` in tests/scripts/test_run_log.py asserts it. It also uses the wrong trigger: it fires on any missing cost, not on an agent process whose ending is `killed`. Fix: in i3, sum only the costs the node runs give. Leave the budget substitution and its test to i6, where r10 and the killed ending are built.

### f2 Important fix now: the run carries spend-limit scheduling, provider retries, attempt judging and plan pooling that no line of the batch asks for
- item: i3
- where: scripts/run.py:129
The batch's lines are r8 (run the batch of every attempt), r9 (keep cost, token, session and duration) and r11 (refuse, naming a missing toolchain). The change also brings in these observable behaviours, which none of them asks for:
- `Schedule.fits` and `attempt_graph.reserved`: attempts that would pass the `spend_limit` are left "not started". This goes against r8's "every attempt of the evaluation".
- run.py:166: an attempt whose provider failed is retried, then written `not run`.
- `planned` refuses with "was begun with another …" when the tasks, arms or sample changed.
- attempt_graph.py's `judged`: the ends `broken`, `failed` and `reached outside` come from the time limit, an unexpected question and transcript scanning (transcripts.py), and the hidden check is run (hidden_check.py).
- run_log.py's `denials`, `reviews` and `repairs` counts.

The capability file has no Implementation section that gives any of these. r3, r4 and r5 read attempt ends at `compare`; they do not ask the run to produce them. The item's note says the files move, but the behaviour a move carries still needs lines to stand on. Fix: either add requirement lines for this behaviour to i3 (a spend limit, a retry, the attempt's end from its run and hidden check, the refusal of a changed plan), or take the behaviour out of the batch and leave it to an item that has the lines.

### f3 Minor observation: any refusal of `work batch run` that names no graph run is reported as a missing toolchain
- item: -
- where: scripts/attempt_graph.py:46
The condition is `outcome == "refused"` with no `graph run` in the content. A refusal for any other reason also matches: an unknown batch, a batch not in `building`, a refused request form. The message then says "does not run batch-n, for want of its toolchain: <reason>". The reason text is still passed through, so nothing is lost, but the toolchain claim is wrong. No line names this case. Reproduction: make the stand-in in tests/evaluation_world.py refuse `work batch run` with `{"reason": "no such batch"}`; run.py ends `refused` and blames the toolchain.

### f4 Minor observation: the change is over the size limit
- item: i3
- where: -
The brief's `## Size` gives 18 files, +1459 −9, against a limit of 1000 changed lines. All of it is i3's: scripts/prepare.py (280), run.py (259), attempt_graph.py (147), run_log.py (91) and their tests. The item is rated `large`, about 1900 lines.

### f5 Minor observation: `shop spec decisions --check` fails, at the base as well
- item: -
- where: -
`## Runs` gives `Outcome: failed (base: passed)` for none of the checks: `spec decisions --check` is `failed (base: failed)`, with "spec/decisions/index.md is not what `shop spec decisions` writes". The batch did not cause this. The decisions index stays unchecked until it is regenerated.
