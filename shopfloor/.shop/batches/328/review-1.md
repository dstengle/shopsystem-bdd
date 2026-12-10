---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-328/review-1
kind: review
batch: batch-328
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/349
head: 372577f087219d5066d744082887062ddeda55b8
range: a08ffe9e0abaae9e187576a8158d12ae0b1b9d4a..372577f087219d5066d744082887062ddeda55b8
result: fix-now
---

# batch-328 review 1

## Verdict

The batch builds i1361's lines in `work batch route`, and i1387's status reason. One finding to fix: r17's refusal is only partly built. `work batch reviewed` names `reply outside the findings form` only for a bad `## Earlier findings` line. It does not name it for any other reply that breaks the findings form, and it never gives the reason in the refusal's own fields. The bounded repair (r341/r343, r342/r339) is in `route` only, not in the `work batch next`/`advance` path that `batch.js` drives today. That gap is an observation.

## Findings

### f1 Important fix now: r17's refusal reason is named only for an earlier-finding line, and never as the refusal's reason
- item: i1387
- where: plugin/scripts/batch_findings.py:160
r17 says: when the reply does not conform to the findings form, refuse and name the reply and the `reply outside the findings form` reason. The change puts `OUTSIDE` in exactly one refusal, the message of `_earlier`. Every other way a reply breaks the form still refuses without that reason:
- `_sections` (an unknown `## ` heading, or a line before the first section);
- `parse_findings` (Verdict missing, Findings missing);
- `_findings` (a bad `### ` heading, grade, triage, no `- item:`/`- where:`, a fix now finding with no text);
- `_value`.

The model's execution module now declares `conclude(review, batch) outcomes: done | refused: reply outside the findings form`. Yet even the one refusal is raised as `Refused("<rel>: reply outside the findings form: ...")`, with no `reason=` and no `names=`. A driver that reads the envelope therefore never sees the declared reason. Compare `backlog_chore.py:206-207` and `shop_project.py:41`, which pass `reason=` and `names=`. The test `test_a_reply_outside_the_findings_form_is_refused_naming_it` checks only the `- f1: done` case, and only in stderr.

Fix:
- Raise every form refusal of `parse_findings`, through `_sections`, `_findings`, `_value` and `_earlier`, with `reason=OUTSIDE` and a name of the reply (the findings file, the line). One way is to catch them in one place in `parse_findings` and re-raise them with the reason.
- Add a test case for another non-conforming reply, for example one with no `## Verdict`, that asserts the envelope's reason.

### f2 Important observation: the third refused submit parks only in `work batch route`; the driver batch.js runs never parks
- item: i1361
- where: plugin/scripts/batch_next.py:74
r343 and r339 say the driver parks the item at the third refused submit in a row. The parks are built only as routing decisions in `batch_route_review.py`. `batch.js` drives a batch through `work batch advance` (decision 0177), and `batch_next.pick` is unchanged:
- it still returns `fix task` for a clash, and for `bare`, at any count;
- it computes `clash` before any submit, so for a conflict `work batch review` is never run and the count never rises.

`batch_advance.py` reads `batch_refusals` only for a task's finishes (r290), never `submit_key`. So in the live workflow a conflict that the repairs do not settle is still repaired with no bound, apart from `batch.js`'s "same step three times" guard.

The change did update `pick` for r342 (the changelog says "`work batch next`'s `fix task` names the same one task"). That shows `next` is treated as a driver of these lines, but r343 and r339 were left out of it.

What I read: `batch.js` lines 80-196 call only `advance`. A grep for `submit_key` and `PARK_AT` finds them only in `batch_route_review`, `batch_route_build`, `batch_advance` (finishes) and `batch_refusals`.

Worth an item: have `advance` take `park item` at the third refused submit, as it does for r290.

### f3 Minor observation: a batch's refused-submit count is not forgotten when the route parks an item
- item: i1361
- where: plugin/scripts/batch_route_review.py:103
The route's `_park` asks for a park but never runs `batch_refusals.forget` on `submit_key`. The count is forgotten only when a submit is done. After the park at three, the next submit can be refused for the same reason, for example a conflict between two remaining items. That makes the count 4, and the route parks again at once with no repair.

The lines allow this ("at least three"). It differs from a task's finishes, whose count `advance` forgets at a park (`batch_advance.py:105`).

Reproduction: three items, A conflicting with B and B conflicting with C. Refuse the submit three times, so B is parked. The next refusal (A against C) parks again without a repair.

### f4 Minor observation: an uncited commit a task branch merged from a branch that is not a task's own is now nobody's to amend
- item: i1361
- where: plugin/scripts/batch_queries.py:76
`uncited(..., own=True)` now reads only first-parent lines. An uncited commit that reaches a task branch only through a merge is not on that branch's first-parent line, so it is found on no task's line. That happens when it comes from a task whose item is since parked, or from a branch outside the plan. `work batch review`'s own check (`batch_commits.uncited` without `own`) still refuses the submit naming it. But `pick`'s `bare` and r342's `repair_uncited` both return None, so the refusal has no repair step and the route has no decision that takes it.

No client does this today. What I read: `batch_commits.py:15-23` and the `own` call at `batch_queries.py:84`.

### f5 Minor observation: the change is over the size limit
- item: -
- where: -
28 files, +813 -195, which is 1008 changed lines against a limit of 1000. Most of it is i1361: four new lines and two retired ones, the scenarios, `batches_handlers_submit_refused.py`, the route decisions and the code-map rows.
