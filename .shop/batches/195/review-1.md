---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-195/review-1
kind: review
batch: batch-195
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/216
head: cebbcf1b71213780d630ed2309bc609ec36108ab
range: 5c7d9b4ec339e7b249ddb0d3a5c782232e05ee40..cebbcf1b71213780d630ed2309bc609ec36108ab
result: clean
---

# batch-195 review 1

## Verdict

The batch builds all four lines of b928 (upgrades#r53, upgrades#r54, applying#r66, decisions#r27). The three changed assertions gain only the `kind:` entry the item's answer allows; nothing is removed or weakened. The size is under the limit, every run passed, and no judgement decision is broken. There is nothing to fix before the merge; five observations.

## Findings

### f1 Minor observation: the upgrades package now imports model_adapter, and through it the contract registry
- item: b928
- where: scripts/upgrades/migrate_upgrade_kinds.py:7
Risk checked: the `upgrades-apart` contract of `.importlinter` forbids the upgrades package the Python modules of registry, because `spec/model/upgrades.md` does not import registry. The step imports `model_adapter` only for the constant `KIND` ("adapter"). `scripts/model_adapter.py` imports `contract_publish` and `contract_registry` at its top. `scripts/migrate` therefore loads the registry on every run, the SessionStart hook's `migrate status --hook` included.
The run still says KEPT. From reading `.importlinter`, the flat modules of `scripts/` are no root package, so import-linter sees only the direct import. I read the imports and ran nothing. No heavy dependency (clingo, pgf) comes in at import time by this path. Reading the word `adapter` from a module with no registry import would avoid it.

### f2 Minor observation: the notes example's README still shows its files without kind:
- item: b928
- where: docs/examples/notes-cli/README.md:72
The batch gave `kind:` to the example's `spec/index.md`, both vocabulary files and its capability, and to the tutorial's copies. The README beside them shows the same four frontmatters without it (lines 72, 140, 162 and 185), so it no longer shows the files as they are. `docs/reference/domain-model.md:123` likewise gives a vocabulary file's frontmatter as `id:` and `module:` only. Fix: add the `kind:` line to each.

### f3 Minor observation: the plain output of spec forms does not give the kinds its vocabulary entry says it gives
- item: b928
- where: scripts/model_forms.py:139
The entries of the kind form and the frontmatter form say the kinds and required fields are "as `shop spec forms` gives them". Only `--json` prints them (`frontmatter`). The text output still prints the name, path and writer of each form and nothing of `FRONTMATTER`. No requirement line of the batch asks for the text output, so this is not a wrong answer. A session told to read `spec forms` to learn a form does not see its kinds without `--json`.

### f4 Minor observation: the table is called the one statement, but other writers keep their own
- item: b928
- where: scripts/model_forms.py:3
The module docstring and its row in `docs/reference/modules.md` say `FRONTMATTER` is the one statement of kinds and id types, and that each command writing such a file takes its `kind:` from it. I read two writers that do not. `scripts/record_write.py:17` keeps its own `HISTORY` of analysis and design to `record`, the same mapping `model_work.py` now derives from the table. `scripts/backlog_model_module.py:48` writes a model file's kind from the item's block. `kind: item`, `quote`, `batch`, `review`, `defect` and others are literals too. All agree with the table today. A later change of the table alone would not reach them. Fix: derive `record_write.HISTORY` from `model_forms.RECORD`, or narrow the claim.

### f5 Minor observation: the capabilities and decisions of a nested adapter spec get no kind:
- item: b928
- where: scripts/upgrades/migrate_upgrade_kinds.py:28
`_files` reads only the root's `spec/`. A capability, vocabulary file or design-decision kept at `adapters/<name>/spec/` that says no kind is left as it is by the 0.47.0 step. The 0.46.0 step also reads the root's `spec/` alone, and the kind form's entry names the folders without saying whether a nested spec's count, so no line clearly asks for it. The item says b930 will check for `kind:`; if that check runs with `--root adapters/<name>`, it would refuse files no upgrade step gave a kind. Settle it in b930's lines before that check is built.
