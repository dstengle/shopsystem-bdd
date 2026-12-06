---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-267/review-1
kind: review
batch: batch-267
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/289
head: 55080e8a9cdf6d257d4d41d3b58b6a7bc410e9b4
range: 5f52c070075074e2a542578cef83d84a5b8c68ee..55080e8a9cdf6d257d4d41d3b58b6a7bc410e9b4
result: clean
---

# batch-267 review 1

## Verdict

The batch builds b1206's three lines. r238 and r239 are built in `batch_tasks.checked`: the layout refusal now runs only when the task worktree's `.shop/delivery.toml` holds `layout` under `[code] rules`. r240 is built in `batch_brief.checks`: when no `[review] checks` are given, `tools size` runs only with the `size` rule and `tools check` only with the `layout` rule. g228 is retired the proper way (new ids, `retired:` updated, removed from the corpus and `cli.toml`), and the code map has rows for the new and changed files. Every run passed at `Head:` and at the base. I found nothing to fix now; there are two observations.

## Findings

### f1 Minor observation: an unknown code rule is accepted and silently ignored
- item: b1206
- where: plugin/scripts/delivery_settings.py:50
`code.rules` accepts any list of texts (`_texts`), and `code_rules` returns whatever strings are listed. A typo is therefore never reported, and the rule it was meant to turn on is simply off. Reproduction: `shop work settings set code.rules '["layouts"]'` is accepted and committed. After that, `shop work batch done` no longer refuses a layout path, and the default review drops `tools check`. Neither the settings form nor `problems()` says anything. Hardening: accept only `layout` and `size` in the form's check for `code.rules`.

### f2 Minor observation: this repository loses its own layout refusal until `code.rules` is set
- item: -
- where: -
This repository's `.shop/delivery.toml` holds no `[code]` table, and a task cannot change `.shop/`. From the merge until the session runs `shop work settings set code.rules '["layout", "size"]'`, `shop work batch done` here will accept a layout path in a Python file. The review still catches one, because this repository names its own `[review] checks`, including `tools check`. The item's Notes plan this step after the merge; it is listed here so it is not missed.
