---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-376/review-1
kind: review
batch: batch-376
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/397
head: 6ae17c5f304dcaa5520d479470cb882b4184f8ad
range: 89b695d7c48545734f5ea1248e365724d9fd8ae7..6ae17c5f304dcaa5520d479470cb882b4184f8ad
result: clean
---

# batch-376 review 1

## Verdict

The batch builds all eight lines of i1511, and nothing needs fixing before the merge. Each new line keeps the triggers, conditions and responses of the line it retires and changes only the noun. The old ids are in `retired:`. The step handlers changed only their nouns and comments, and every assertion is as it was. No code under `plugin/` changed, and no line asks for any. The judgement decisions are met, and the size is under the limit. Every check in the brief's runs passed at the head and at the base. Those runs include no run of the scenarios, so I judged them by reading the handlers and not from a test result.

## Findings

### f1 Minor observation: code and tests still cite the retired ids and the retired term
- item: i1511
- where: shopfloor/plugin/scripts/upgrades/migrate_upgrade_commands.py:1
The risk I checked was a live reference left to an id or a term this batch retires. I searched the tree outside `.shop` for both.

The module docstring still cites `upgrades#r61` and `upgrades#r62` and says "old command lines". `shopfloor/tests/scripts/test_migrate_upgrade_commands.py:1` cites `upgrades#r61`. The docstrings of `shopfloor/plugin/scripts/tools_grammar.py:155`, `shopfloor/plugin/scripts/tools_session.py:3` and `shopfloor/plugin/scripts/tools:40` still say "install command" or "venv command".

A reader who follows these ids reaches a retired line. Behaviour is not affected. i1511's notes leave the docstrings to i1447, but i1447's own text lists only the docs, skills, prompts, purposes and prose as left for it. The fix is to name the docstrings and these ids in i1447: `upgrades#r61` is now r69 and `upgrades#r62` is now r70.

### f2 Minor observation: two code-map rows give retired ranges of toolchain ids
- item: i1511
- where: shopfloor/docs/reference/code-map.md:661
The row of `analysis_tools_handlers_grammar.py` says "toolchain r25-r31", and the row of `analysis_tools_handlers_platform.py` at line 662 says "toolchain r30-r32". The batch updated the docstrings of both files to "r25-r37" and "r32, r36, r37", so the map and the files now disagree.

The rows at lines 11, 12, 370 and 662 also keep "install command" or "old command lines". No Python file was added, moved or split, so the rule that a new concern gets a row is not broken. i1511's notes leave these rows to i1447, whose text does not name the code map. The fix is to bring the rows into step there.

### f3 Minor drop: a space is missing after a colon in the SHOWN table
- item: i1511
- where: shopfloor/tests/scenarios/analysis_tools_handlers_thens.py:144
The renamed key is written without the space the other entries have. It is only a matter of style, and ruff passes.

```python
"the pip installation ":r"Tried: (.+ -m pip install \S+)"
```
