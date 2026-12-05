---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-225/review-1
kind: review
batch: batch-225
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/248
head: f78b6949cb571eb5fc27009c439566967c4a405e
range: 4134c26a1cee0603783620e4c792e12fc790d14f..f78b6949cb571eb5fc27009c439566967c4a405e
result: clean
---

# batch-225 review 1

## Verdict

The batch builds both items. b1017 renames the plugin to shopfloor, adds the folder's own marketplace file, renames every `shopsystem-bdd:<name>` agent and skill, changes the docs' install lines and adds an upgrading section. `measure batch` still reads the old reviewer name. b1072's README has the sections the item asks for, in its order. Its refused parse and its `spec logic` clash are tested against real command output, and the Skills and Agents tables now live on docs/index.md. Nothing needs fixing now. There are three observations: an old cache-path lookup the rename leaves behind, a test that no longer covers the root marketplace file, and checks that never ran.

## Findings

### f1 Important observation: the generated conftest still looks for the plugin in the old cache folder
- item: b1017
- where: plugin/scripts/upgrades/migrate_init.py:127
Since b1017, the plugin installs as `shopfloor@shopfloor`, so its cache folder becomes `~/.claude/plugins/cache/shopfloor/shopfloor/<version>`. The commands reference this batch edits already shows that path. But the conftest template that `migrate init` writes into consuming repositories still searches only the old folder:
```
places += sorted((home / "plugins" / "cache").glob("*/shopsystem-bdd/%s/scripts" % version))
```
The risk: a consumer's pytest run with no `$CLAUDE_PLUGIN_ROOT` and no PYTHONPATH can no longer find `work_items` after the rename, and stops with its `UsageError`. I checked the template (lines 117-132): it has no other fallback. Conftests already written into consumers' repositories carry the same glob. The new "From 0.50 to 0.51" section of docs/upgrading.md says "your repository is read as it is", which does not hold in that case. No line of b1017 names this lookup, and its test only searches for `shopsystem-bdd:`, so this is an observation. Fix in an item of its own: glob both plugin names (or `*/*/<version>/scripts` holding `work_items.py`), and add an upgrade step that rewrites the conftest already in consumers' repositories.

### f2 Minor observation: test_retirement no longer checks the shop root's marketplace file
- item: b1017
- where: tests/scripts/test_retirement.py:89
The test used to compare the description in the shop root's `.claude-plugin/marketplace.json` with plugin.json's. It now reads the plugin folder's own new marketplace file. The rewrite was forced: the root file sits outside the chore's files and still lists the plugin as `shopsystem-bdd` from `./shopfloor/plugin`, so the old test would find no entry named `shopfloor` and fail. Until the session changes the root file after the merge (as b1017's notes say it will), the root marketplace offers a plugin under a name its manifest no longer has, and no test notices. Once the session changes the root file, add a check that the root file offers `shopfloor` with plugin.json's description.

### f3 Minor observation: none of the brief's checks ran, so size, lint, features and decisions are unchecked
- item: -
- where: -
All five runs in `## Runs` exited 2, at Head and at the base alike: they call `scripts/tools`, `scripts/features` and `scripts/spec` from `shopfloor/`, but the scripts are in `plugin/scripts/` (CLAUDE.md: `python3 plugin/scripts/...`). So they are not this batch's failures, but `tools size`, `tools check`, `features generate --check`, `features bindings --unbound` and `spec decisions --check` were never run on this change. By reading, the two new test files are 89 and 97 lines, under the 300-line limit, and no `.feature` file changed. Also, `## Rules` says the repository has no CLAUDE.md, but the worktree has one at its root. I reviewed the change against it: no Python file goes over 300 lines, and the two new files are test modules, which the code map does not list (it lists test helpers only). The command `work` runs for these checks should use the context's `plugin/scripts/` paths.
