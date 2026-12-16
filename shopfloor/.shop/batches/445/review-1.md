---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-445/review-1
kind: review
batch: batch-445
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/477
head: 1f48dc5803d8ebb92bc8b2415169bfe833171f23
range: f09bbd89037d8b75f6d51a63d919b40a7c516e15..1f48dc5803d8ebb92bc8b2415169bfe833171f23
result: fix-now
---

# batch-445 review 1

## Verdict

The batch builds all five lines. Two patches do the work. `model_requests` stops checking the resolution of a request this context asked of another against this spec (checking#r219). `work link request` writes a request's `part_of` (context-requests#r63). The existing refusal in `request_moves.request` already builds context-requests#r62, and checking#r220 is pinned by a scenario. Dropping the `resolution` fact affects only `v3`: `v_d4` reads `resolution_of_line`, which is still emitted. The new link command also refuses something no line asks for, and that is the one finding to fix.

## Findings

### f1 Minor fix now: work link request refuses a thread that no line or model outcome asks it to refuse
- item: i1662
- where: shopfloor/plugin/scripts/request_moves.py:207
`link_thread` refuses any `--thread` that does not match `job-thread/<name>`. No line of the batch asks for this. context-requests#r63 only says the request is kept with the job-thread. The batch's own model addition in `spec/modules/tracking.md` gives the operation one outcome only: `operation link(context request, job-thread)  outcomes: done`, with no refusal. `work request --thread` has never checked this form, so the two commands that write `part_of` now treat the same value differently. `docs/reference/commands.md` and the docstring also document this refusal as if a line asked for it.

The refusal does guard something real: `model_requests.py:38` only counts a `part_of` that starts with `job-thread/`. Fix: either remove the refusal, or put it in the spec with a requirement line naming the refusal, and add `refused: job-thread not in the job-thread form` to the operation's outcomes.

### f2 Minor observation: linking a record with no `status:` line changes nothing but prints success
- item: i1662
- where: shopfloor/plugin/scripts/request_moves.py:213
The risk I checked: when a record has no `part_of`, `edit` inserts it with `re.sub(r"(?m)^status:", ...)`. If the record has no `status:` line, the text comes back unchanged. `_change` then commits nothing, but `cmd_link` still prints `q<n> is part of job-thread/...` and says done. Records written by `work request` and `work sync` always have `status:`, and the request form check requires it (`model_requests.py:80`), so no client produces this today. To reproduce, run `shop work link request q1 --thread job-thread/x` on a request file with no `status:` line.

### f3 Minor observation: no test run is among the given runs
- item: -
- where: -
`## Runs` lists only `tools size`, `tools check`, `features generate --check`, `features bindings --unbound` and `spec decisions --check`. No pytest run is listed, so nothing given here shows that the new scenarios pass. That covers g219, g220, g61 and g62, the reworked handlers in `tests/scenarios/checking_handlers_taken_in.py` and the new `tests/scenarios/requests_handlers_link.py`. It also covers the shared `requested_words.spell`, which every request scenario's Then spelling now goes through.
