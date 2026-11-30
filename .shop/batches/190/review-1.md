---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-190/review-1
kind: review
batch: batch-190
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/211
head: ef010908305cef6af0bf7d481afc3b8f89a925b0
range: 749ac01868b3132d4e6ae3c93d7e3b05ca945af4..ef010908305cef6af0bf7d481afc3b8f89a925b0
result: clean
---

# batch-190 review 1

## Verdict

The batch builds b933's two lines and both chores; nothing to fix before the merge. Both `Runs` sets pass at the head and the base. The size is +357 -43, under the limit of 1000. I found no test removed or weakened: the form checker's new exception for `## Behaviour` is what the capability form's entry now says. The change goes against no judgement decision.

## Findings

### f1 Minor observation: a continuation line that is only an argument is rewritten as a command
- item: b933
- where: scripts/upgrades/migrate_upgrade_commands.py:94
`_fenced` passes each line continued by a backslash to `shell` on its own. `BARE` then matches at that line's start, as if a command began there. A continued line begins a command only when the line before ends with an operator (`&&`, `||`, `;`, `|`, `(`). Reproduction, read from the code and not run: a page holding the block below becomes `$ shop \` then `  shop work ready b2`, which is a broken command. The page runs nothing by an old name, so upgrades#r51 says it is kept.

```
$ shop \
  work ready b2
```

A fence with no prompt behaves the same, as it did before this batch. The new test covers only `&& \`. I verified that no `docs/*.md` hit I was shown (a listing of the first 30 lines) has this shape in a shell fence. Fix: join a prompt line with its continuations and call `shell` once on the joined text, with `BARE` anchored at the start of the text instead of at every line.

### f2 Minor observation: an unreadable program ends the upgrade in a traceback
- item: b933
- where: scripts/upgrades/migrate_upgrade_commands.py:44
`read_program` returns None when the probe times out after 60 seconds, or when the program fails to load or never parses. `subcommands` iterates that result directly, so `shop migrate upgrade` would end with a `TypeError` in planning. I read the probe and the six programs: each reaches `parse_args` with no arguments, so nothing triggers this today beyond a slow or damaged installation. It is raised before anything is written. Fix: raise the upgrade's refusal naming the program.

### f3 Minor observation: a command whose subcommand is a variable or is quoted is no longer rewritten
- item: b933
- where: scripts/upgrades/migrate_upgrade_commands.py:26
The earlier pattern accepted an argument starting with `-`, a quote or `$`. `_FIRST` now needs a literal lowercase subcommand. Hooks or settings such as `tools $CMD`, `work "show" b1` and `${CLAUDE_PLUGIN_ROOT}/scripts/work "$@"` were rewritten before and now stay on the old name, which goes in the next release. The entry's "with a subcommand `shop` has" makes a variable undecidable, so this is no plain violation of upgrades#r44, but a hook of this kind would break without being named. Fix: accept a quoted literal subcommand, and say in docs/upgrading.md that a command with a variable subcommand is left for the person.

### f4 Minor observation: r50 says more than the step does for a capability that needs no change or has no Behaviour
- item: b933
- where: spec/capabilities/upgrades.md:793
Line r50 says every capability with no requirement is changed and is kept with a `Behaviour` section. The step leaves alone a capability in no module, and one already in the capability form (which r49 says is kept). It adds no `## Behaviour` to a capability that lacks one. The scenario covers one file that has `area:` and the section, so none of these cases is exercised. Read in `capability` and `_no_empty` of scripts/upgrades/migrate_upgrade_modules.py. A later line could condition r50 on a capability that does not conform and that has the section.

### f5 Minor drop: long lines left in docstrings
- item: b933
- where: scripts/upgrades/migrate_upgrade_modules.py:10
The edited docstring line here and those at tests/scenarios/upgrades_handlers_commands.py:1 and :5 run past the wrapping of their neighbours. `ruff` passes, so this is layout only.
