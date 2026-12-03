---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-03-release-0-50-0-the-plugin-installs-only-what-it-runs-and-shopfloor-in-its-own-folder
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-03
---

# Release 0.50.0: the plugin installs only what it runs, and shopfloor in its own folder

## Done (2026-12-03)

- The person, on the move: "The plugin is an end-user experience so it should only deploy what is necessary to run" (quote-160), written as decision 0170, which supersedes 0165's root packaging.
- Batch 223 (b1061, b1063): $8.07, 21 min. Batch 224 (b1055, b1064, b1062): $11.76, 30 min.
- b1020 done outside a batch (a batch runs from the .shop it moves): PR #246, built by one fresh agent from a brief, reviewed by a second fresh agent; its six findings (grammar location from the running plugin, construct check with no corpus, SessionStart hooks at the shop root, agents' code-map path, docs/history and outside links installed, an upward search past the git top) were fixed before the merge.
- Release 0.50.0 tagged and published (https://github.com/dstengle/shopsystem-bdd/releases/tag/v0.50.0) with a "From 0.49 to 0.50" upgrading section; this repository upgraded to it. Suite on main after the move: 4360 passed, 1 skipped.
- User-experience trial: a copy of shopfloor/plugin/ alone, in a fresh repository, walked the tutorial through `shop work batch start` with every output as the tutorial says; all six hooks exit 0 (measurement 2026-12-03-installed-plugin-tutorial-walk-0-50).

## How this repository is worked now

Run commands from `shopfloor/` as `python3 plugin/scripts/shop ...` (CLAUDE.md). The repository root holds shop.toml, the marketplace file, CLAUDE.md, README and LICENSE. Untracked scratch and worktrees moved by hand to shopfloor/.shop/.

## Filed, not done

b1065 (is_tree accepts any folder of a linked worktree), b1066 (start's refusal names spec/ and features/ literally), b1067 (advance --json prints a text line after the JSON), b1068 (done's layout check reads from the worktree top), b1069 (work directive accepts a subcommand's name), b1070 (delivering an item done outside a batch; b1020 stays idea until then), and the conftest form warning of migrate upgrade on shopfloor.

## Next

b1027 (batches of several contexts), b1028 (dependencies across backlogs), messaging b1013, b613, execution b1014. Waiting on the person: b1017 (rename to shopsystem-plugin), b977, the brainstorming for b947. The person should update the installed plugin to 0.50.0.
