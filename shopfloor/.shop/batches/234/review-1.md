---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-234/review-1
kind: review
batch: batch-234
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/256
head: 46f55cf6b93ed8aa1c874cea9667af620ea5584e
range: 6a7e11c27c0b5bb9138d83f8483e0f25630ef9e2..46f55cf6b93ed8aa1c874cea9667af620ea5584e
result: clean
---

# batch-234 review 1

## Verdict

The batch builds both items. b1100's chore commit touches only its chore files. The README's opening and plugin.json do what the item asks, and `test_plugin_first_screen.py` checks them. b1122 retires r23 and r24 properly: r30 and r31 take them over with `Retires:` entries, and the old ids are added to `retired:`. On a platform that `check_platform` refuses, the hook now gives the platform note in place of the install command, and the `.feature` changes come from `features generate`, as its `--check` run shows. Every run passed at `Head:`, every file is within the size limit, and the code map has a row for the new handler file. There is nothing to fix now. There are three observations.

## Findings

### f1 Minor observation: the platform note also covers an off-pin tool on an unsupported platform, which no line asks for
- item: b1122
- where: plugin/scripts/tools_session.py:55
`note()` calls `check_platform()` for any tool that is behind its pin, so it covers both `missing` and "a version the plugin does not pin". r32 asks for the platform note only while a grammar tool is `missing`. r31, which replaces r24, now holds only on a `supported` platform. So when a tool is off its pin on an `unsupported` platform, no line says what the hook does, and the code gives the platform note. This is what the item's notes want ("names the platform note in place of the install command"), and the other choice would order an install that is bound to be refused. But no line or scenario covers this case. A later item could add the off-pin twin of r32 with its scenario.

### f2 Minor observation: on an unsupported platform the hook still says this at every session start, and the hand-built route it offers does not stop it
- item: b1122
- where: plugin/scripts/tools_session.py:12
The item's title says the hook "says so once". The hook gives one line, but it gives it at every session start, because nothing records that it was already said. No line asks for once per repository, so this does not fail a line. `PLATFORM_NOTE` offers "build GF 3.12 by hand and set $SHOPSYSTEM_GF to its gf". On macOS that fixes `gf` alone: `pgf` and `gf-rgl` stay missing, because `check_platform` refuses the whole install. So even a user who follows the note keeps getting it at every start, and the note says nothing about `pgf` or `gf-rgl`. Reproduction (read, not run): on Darwin arm64, with `$SHOPSYSTEM_GF` set to a GF 3.12 binary and no pgf wheel, `off()` still returns `pgf missing; gf-rgl missing` and the hook prints the note.

### f3 Minor observation: no run shows the r30 to r32 scenarios passing
- item: b1122
- where: tests/scenarios/analysis_tools_handlers_platform.py:23
`## Runs` has `features generate --check` and `features bindings --unbound`, but no pytest run of the toolchain scenarios. So r30 to r32, the sitecustomize that sets the platform, and the "no install command" check in `prints_note` are not shown to pass at `Head:`. I checked that `tools_grammar.probed()` does not depend on the platform, so on Darwin the hook gets as far as `check_platform`, and I saw no fault in the handlers. Even so, the scenarios' outcome was not checked here.
