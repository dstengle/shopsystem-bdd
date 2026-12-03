---
id: measurement/missingmass.io/shopsystem/shopsystem-bdd/2026-12-03-moved-layout-recheck-0-49
kind: measurement
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-03
---

# Moved layout, release candidate 0.49.0, re-run after two fixes

Ran the scripts at /home/vscode/shopsystem-bdd/scripts/shop on a new empty git repository at /tmp/tmp.Y1Gp17K5cq (mktemp -d, no remote, identity Trial / trial@example.org, branch master). Its context.toml held `spec = "specification"` and `shop = "work"`, written before any command and not committed by me.

Note on running: `shop` has no `--root` (`shop --root <dir> migrate init ...` printed `shop: error: argument command: invalid choice`, `outcome: refused`, exit=2; the repository was not touched). Every command was then run with the target as working directory through `env -C /tmp/tmp.Y1Gp17K5cq python3 .../shop ...`. The rules allowed one plain command per call, so exit statuses were not echoed; no run printed an error, and each ended with an outcome line.

## 1. shop migrate init --id bounded-context/example.org/notes/notes-cli --purpose "A command-line tool that keeps short notes."

Output:
```
warning: this bounded context is founded on the branch master, not the base branch main; its batches fork from main: rename it with git branch -M main, or set base in .shop/delivery.toml
wrote .gitignore
wrote features/.gitkeep
wrote specification/capabilities/.gitkeep
wrote specification/index.md
wrote specification/modules/.gitkeep
wrote specification/universal.md
wrote specification/vocabulary/.gitkeep
wrote tests/scenarios/conftest.py
wrote work/backlog/.gitkeep
wrote work/delivery.toml
wrote work/plugin-version
wrote work/records/README.md
outcome: done
```

## 2. git status --short and git show --stat HEAD

`git status --short` printed nothing (clean tree).

`git show --stat HEAD`: commit 5bf6e5cc6b737b6530f91e65abb369e4548b12d6, author Trial, message `migrate init: bounded-context/example.org/notes/notes-cli`, 13 files changed, 119 insertions:
```
 .gitignore                          |  4 ++++
 context.toml                        |  2 ++
 features/.gitkeep                   |  0
 specification/capabilities/.gitkeep |  0
 specification/index.md              | 15 ++++++++++++++
 specification/modules/.gitkeep      |  0
 specification/universal.md          | 18 ++++++++++++++++
 specification/vocabulary/.gitkeep   |  0
 tests/scenarios/conftest.py         | 41 +++++++++++++++++++++++++++++++++++++
 work/backlog/.gitkeep               |  0
 work/delivery.toml                  | 32 +++++++++++++++++++++++++++++
 work/plugin-version                 |  1 +
 work/records/README.md              |  6 ++++++
```
context.toml is tracked after step 1 (in the commit, with 2 lines added).

## 3. shop work context paths
```
spec: /tmp/tmp.Y1Gp17K5cq/specification
features: /tmp/tmp.Y1Gp17K5cq/features
tests: /tmp/tmp.Y1Gp17K5cq/tests
code: /tmp/tmp.Y1Gp17K5cq/scripts
shop: /tmp/tmp.Y1Gp17K5cq/work
outcome: returned
```

## 4. shop spec check
```
0 violations, 0 warnings, 0 unresolved references, 0 file problems
outcome: passed
```
No file problem printed.

## 5. shop work idea "A command-line notes tool"
```
b1 "A command-line notes tool" idea
outcome: done
```
`git show --stat HEAD`: commit a0a8c6252338b3a4837b0b1fea4dc8f098ca26b7, message `work idea: b1 "A command-line notes tool" idea`, 1 file changed, 12 insertions:
```
 work/backlog/b1.md | 12 ++++++++++++
```

## Where files landed

A listing of the target (excluding .git) after step 5 showed no `spec/` folder and no `.shop/` folder. Files sit under specification/, features/, tests/, work/ (work/backlog, work/records, work/delivery.toml, work/plugin-version), plus context.toml and .gitignore at the root. No `scripts/` folder exists, though `context paths` names one for code.
