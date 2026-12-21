---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-517/review-1
kind: review
batch: batch-517
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/561
head: 891d19d2f8f14f7f8a3efaf4a62a52600ac0fc96
range: 35a0e33a9cac0243c8776957ac96f76215d0951b..891d19d2f8f14f7f8a3efaf4a62a52600ac0fc96
result: fix-now
---

# batch-517 review 1

## Verdict

The batch does its chore by reading: the fixture group ids are held in a form the upgrade step leaves, and the tests that read this repository's spec and features accept both shapes. Two findings to fix: a docs check loosened further than the upgrade needs, and a code-map row the change makes stale. No judgement decision is broken, and the size is well under the limit.

## Findings

### f1 Important fix now: the docs' quote check no longer catches a wrong group tag
- item: i1776
- where: tests/scripts/docs_gherkin.py:124
`quote_problems` now strips the group tag from both the page's scenario and the feature file's before comparing them. Before the change, a page quoting a scenario with a group tag its feature file does not have (`@g99 @r14` for `@g14 @r14`), or with the tag missing, was a problem. Now it passes, today and on every context whose features still carry group tags. The module's docstring still says a quoted scenario is "as that file has it, line for line", which is no longer true. This is an assertion loosened beyond what the item needs: the only new case is a feature file with no group tag, once the upgrade has run, quoted by a page that still has one.

Fix: compare exactly first, and strip the page's group tag only when the file's scenario has none, for example:

```python
have = known[title][1]
if title in known and lines != have and not (untagged(have) == have and untagged(lines) == have):
```

(with `have` read after the `title in known` test). Say the exception in the docstring's bullet, and add a case to `tests/scripts/test_docs_lines.py` that breaks a page's group tag and expects "is not as".

### f2 Minor fix now: the code map's row of upgraded_suite.py does not say the two catalogue steps
- item: i1776
- where: release/upgraded_suite.py:24
The script now also runs `shop spec rules --write` and `shop spec constructs --write` after the upgrade and the generation, and prints the commands it ran. Its row in `docs/reference/code-map.md` (line 1012) still says it runs only `shop migrate upgrade` and `shop features generate`, then pytest. The map is binding under `CLAUDE.md`, and the chore lists that file among those it may touch, but the change leaves it alone. Fix: add the two catalogue commands and the printed line of commands to the row.

### f3 Important observation: a refused upgrade step is not noticed, so the check can pass on a copy that was never upgraded
- item: i1776
- where: release/upgraded_suite.py:67
The risk I checked was whether `any(step(folder, *args) for args in STEPS)` stops on a step that did not do its work. `step` returns the command's exit code, and a `shop` command exits 0 on a refusal and a failed check (decision 0156; `exit_of` in `plugin/scripts/adapter_cli_respond.py` gives 1 only for `broken`). `upgrade` in `plugin/scripts/upgrades/migrate_upgrade.py` reports "migrate changed nothing" with a return of 1, for example when git has no identity or a step cannot make every change, and that becomes exit 0. The script would then print "upgraded_suite: ran shop migrate upgrade; ...", run the suite on the copy as it was, and pass. The same holds for the two catalogue steps added here. Reading the exit is older than this batch, but this script is the item's only check. `step` also prints the command's stderr only on a non-zero exit, so the refusal's reason is not shown.

I found nothing that would make the upgrade refuse in this repository today: `.shop/plugin-version` is 0.85.2, the plugin is 0.86.1, and the open-batch bar applies only below 0.47.0. Hardening: run the steps through `plugin/scripts/shop-ci`, which exits 1 on refused or failed (decision 0181), or read the `outcome:` line.

### f4 Minor observation: the runs given do not show the chore's check or the suite
- item: i1776
- where: -
The brief's runs hold the size, features, bindings and decisions checks only. Neither `python3 release/upgraded_suite.py` nor a pytest run of the suite at the head is among them, so that the 39 tests pass before and after the upgrade was not checked by this review beyond reading the change. `shop work batch done` is said to run the chore's check. Its output is worth a look for the line "upgraded to 0.86.1", which shows the copy really was upgraded.
