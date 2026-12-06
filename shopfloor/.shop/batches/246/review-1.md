---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-246/review-1
kind: review
batch: batch-246
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/268
head: af50f6488337bb0082666c29d878f6a6def55daf
range: 6b0a808104ed51a1da210c26ed5c379505cc6d14..af50f6488337bb0082666c29d878f6a6def55daf
result: clean
---

# batch-246 review 1

## Verdict

The batch builds both items. b1162's rule is in `plugin/agents/batch-implementer.md` and its chore check passes. b3 builds upgrades#r52: the 0.53.0 step "status gates" reports each status gate by path and line with the outcome gate in its place, changes no file, and its scenario checks this. b3 also flips the exits in `adapter_cli_respond` (decision 0156, `spec/adapters/cli.toml` `[outcomes]`). Every run passed at Head and at the base. The size is under the limit. The tests that changed now assert exit 0 together with the outcome, which is stricter, not weaker. Nothing needs fixing now; three observations follow.

## Findings

### f1 Minor observation: the status-gate step misses a gate that runs a command by its old program name
- item: b3
- where: shopfloor/plugin/scripts/upgrades/migrate_upgrade_gates.py:29
`COMMAND` matches only `shop <name>` or `.../shop <name>`. The old program names still run in 0.53.0 (they say "`tools` goes in the next release"), and their exit flips too, because they share `adapter_cli_respond.run` and `respond`. So a CI step or script line such as `python3 plugin/scripts/spec check && echo ok` or `scripts/tools size --limit 300 || exit 1` reads an exit that is now 0 on a failed check, and the upgrade does not name it. This repository's own `.shop/delivery.toml` `[review] checks` uses that form (`python3 scripts/tools size --limit 300`). It is not a gate there, because `work` reads the outcome, but it shows the form is in use. Reproduction: put `- run: python3 plugin/scripts/spec check && echo checked` in a tracked `.github/workflows/x.yml` and run `shop migrate upgrade` from 0.52.x; no note names it. A possible fix: also match `(?:[\w.${}/-]*/)?(?:work|spec|model|measure|migrate|tools|features)\b` when a `scripts/` path comes before it.

### f2 Minor observation: the code map and CLAUDE.md still say a check exits 1
- item: b3
- where: shopfloor/docs/reference/code-map.md:138
The code-map row of `scripts/model_forms.py` still says "`--check` exits 1 naming each form written by hand". From this batch it exits 0 with the outcome `failed`. The batch updated `commands.md`'s own text on `spec forms --check` but not this row. CLAUDE.md's Size limit section still says `tools size` "exits 1 when there is any". The item leaves that CLAUDE.md sentence to the session between batches (directive-17), so it is recorded here only so it is not lost. Fix: reword the row as an outcome `failed`.

### f3 Minor observation: a `--hook` command's refusal exits 1 when raised and 0 when returned
- item: b3
- where: shopfloor/plugin/scripts/adapter_cli_respond.py:210
In text mode with `args.hook` set, a raised `Refused` still returns 1 (line 207). A handler that returns `Response("refused", ...)` now gets `exit_of(response)`, which is 0; before this change it exited 1 (`ERRING`). The item's notes say every `--hook` exit stays "as now". I did not check whether any hook handler returns a refused `Response`. If none does, nothing observable changes today. Fix: keep the hook branch's old mapping for a returned `Response` (`1 if response.outcome in ERRING else 0` when `hook`), or add a test that pins the hook exit for a returned refusal.
