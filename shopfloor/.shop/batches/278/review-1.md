---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-278/review-1
kind: review
batch: batch-278
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/300
head: 4a6629ee2b0217a3c02bb6f7942f30ab0473317b
range: a1bd1fe580dc1efd97ff7abbfd4698396480f2a8..4a6629ee2b0217a3c02bb6f7942f30ab0473317b
result: fix-now
---

# batch-278 review 1

## Verdict

The batch builds all nine lines of b1191 (r1 to r9): the handoff, superseding the earlier open one, taking one up, both refusals and the SessionStart hook. The `.feature` file is generated. The grammar changes in `spec_lf_read`, `spec_lf_request` and `spec_steps4_request` only keep decisions#r9 parsing now that "summary" is a noun of its own. Two small findings to fix: a refusal that no line asks for, and the new files missing from the module table.

## Findings

### f1 Minor fix now: an empty summary is refused, and no line asks for that
- item: b1191
- where: shopfloor/plugin/scripts/handoff.py:118
`hand_off` refuses a summary that is empty or only whitespace ("the summary is empty: give what you were doing, ..."). So `shop work handoff ""` gives the outcome refused. No line of handoffs (r1 to r9) names this refusal, and the capability has no Implementation section that gives it. Decision 0115 also says every refusal with a business outcome is a core line. The fix is one of two: drop the check so that r1 keeps whatever summary is given, or put the refusal in a requirement line of its own (a new id in handoffs) with its scenario.

### f2 Minor fix now: the new handoff files belong to no module in `.shop/modules.toml`
- item: b1191
- where: shopfloor/.shop/modules.toml:15
Decision 0151 says which Python files carry a module's code is declared in `.shop/modules.toml`. The handoffs capability is in module `tracking` (`spec/index.md`, `module: tracking`). But tracking's patterns (`backlog_*`, `request_*`, `conversation_*`, `directive*`, ...) do not match `scripts/handoff.py`, `scripts/handoff_gather.py` or `scripts/handoff_cli.py`. So `spec coupling` does not see these files, including `handoff_gather`'s imports of `batch_plan`, `epic` and `directive`. I checked the table in the Tree: `epic*.py` is missing too, which is older than this batch. Fix: add `"scripts/handoff*.py"` to `[tracking] files`.

### f3 Minor observation: the senses' guard bound was raised past what the new lines need
- item: b1191
- where: shopfloor/tests/scripts/test_grammar4_guards.py:57
`SENSES` went from 400 to 460. By the docstring's own count the handoffs lines need 404 (2A(A-1) = 364 with A = 14, plus 40). The extra 56 are headroom for a 15th attribute entry no line adds yet. The guard's documented policy allows raising a bound as a change of its own (commit 111fa3af9 is one), but the bound could be 404 or a little above, so a multiplying generator is still caught as early as before.

### f4 Minor observation: the change is over the size limit
- item: b1191
- where: -
`## Size` gives 26 files, +995 -14 = 1009 changed lines, over the 1000-line limit. All of it is b1191. Most of it is the new handoff module (handoff.py 166, handoff_gather.py 82, handoff_cli.py 51 lines), its scenario handlers (250 lines) and the generated feature and corpus (256 lines).
