---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-262/review-1
kind: review
batch: batch-262
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/284
head: a11cba1f819362b75c72fab46c23acb8a83b0f1f
range: bfd22b1c616f15c6859e553c7260e93327863886..a11cba1f819362b75c72fab46c23acb8a83b0f1f
result: fix-now
---

# batch-262 review 1

## Verdict

The batch builds all eight requirement lines of b172, b186 and b192. `tools check` passed at the base and fails at `Head:` with three ruff errors, all in b172's files. That is one finding to fix.

## Findings

### f1 Important fix now: `tools check` fails at Head on three ruff errors b172 brought in
- item: b172
- where: plugin/scripts/decision_amend.py:52
`python3 plugin/scripts/tools check --base bfd22b1c6` is `failed` at `Head:` and was `passed` at the base. The ruff section of its output shows why:

```
plugin/scripts/decision_amend.py:52:19: FURB188 [*] Prefer `str.removeprefix()` over conditionally replacing with slice.
tests/scenarios/decision_tiers_handlers_foundation.py:71:5: RET501 [*] Do not explicitly `return None` in function if it is the only possible return value
tests/scenarios/decision_tiers_handlers_foundation.py:71:5: PLR1711 [*] Useless `return` statement at end of function
```

Both files are new or changed by b172 (commits 2478e5ff3 and 0724ed55d). The batch breaks a check that held on main, so the pull request cannot be merged clean. Fix:
- In `founded`, write `ref = ref.removeprefix(prefix)` in place of the conditional slice.
- Drop the trailing `return None` from `verifies` in `tests/scenarios/decision_tiers_handlers_foundation.py`.
- Run `tools check` again and confirm it passes.

### f2 Minor observation: a zero count always gives a `resp` of `neg`, whatever the line's own polarity
- item: b192
- where: plugin/scripts/spec_lf_facts.py:225
The new branch writes `self.emit("resp", self.acts, "neg", k, d, x)` with `neg` fixed in the code. The branch above it asks `spec_lf_modal.polarity`. So a line like "shall not print fewer than one stage", which demands at least one, would also be read as forbidding the act, if a negated count reaches this walk. No line of the batch asks for that case, and I did not check whether a negated count gets this far. Worth a world row when one does.
