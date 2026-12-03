---
id: measurement/missingmass.io/shopsystem/shopsystem-bdd/2026-12-03-moved-layout-walk-0-49
kind: measurement
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-03
---

# A moved layout, walked through the start of the tutorial, 0.49.0 release candidate

## What was run

`python3 /home/vscode/shopsystem-bdd/scripts/shop ...` (GH_TOKEN unset), in a new empty git repository
(`/tmp/tmp.p6y0s08xA1`, `git init -b main`, no remote). Before `shop migrate init`, a `context.toml` was written:

```
spec = "specification"
shop = "work"
```

Then docs/tutorial.md from "Before you start" through step 6 (`shop work ready b1`), with its example values. Wall
times are from the shell around each command (milliseconds). Every command printed a final `outcome: ...` line.

Skipped: `git remote add origin` (no remote), every `git push` (steps 3 and 5), and `shop work quote` (the tutorial
says it is not run there). The two files the tutorial has the session write (`spec/index.md`, `spec/vocabulary/shared.md`)
were written at `specification/index.md` and `specification/vocabulary/shared.md` and committed with `git add` and
`git commit`. No command printed `not pushed`.

## Commands

| command | exit | outcome line | wall |
|---|---|---|---|
| `migrate init --id bounded-context/example.org/notes/notes-cli --purpose "..."` | 0 | done | not timed (first run; timer broke) |
| `spec product example.org/notes --purpose ...` | 0 | done | 105 ms |
| `spec actor "the writer"` | 0 | done | 95 ms |
| `spec job keep-notes ...` | 0 | done | 98 ms |
| `spec job find-notes ... --needs keep-notes` | 0 | done | 94 ms |
| `spec job clear-notes ... --needs keep-notes` | 0 | done | 98 ms |
| `spec subdomain note-keeping --type core --serves x3` | 0 | done | 103 ms |
| `spec context bounded-context/.../notes-cli --addresses note-keeping --shop example.org/notes/shop` | 0 | done | 143 ms |
| `spec assign keep-notes --to ...` | 0 | done | 137 ms |
| `spec assign find-notes --to ...` | 0 | done | 144 ms |
| `spec assign clear-notes --to ...` | 0 | done | 142 ms |
| `work context keep bounded-context/example.org/notes/notes-cli` | 0 | done | 157 ms |
| `work inspect` | 0 | passed ("the shop keeps every part of its configuration") | 136 ms |
| `spec check` (step 3) | 1 | failed ("0 violations, 9 warnings, 0 unresolved references, 1 file problems") | 160 ms |
| `work idea "A command-line notes tool"` | 0 | done (`b1 ... idea`) | 132 ms |
| `work shape b1 --note ...` | 0 | done | 132 ms |
| `work line b1 --capability notes --narrator "the person" --module notes-cli ...` | 0 | done | 130 ms |
| `work line b1 --into notes --model ...` | 0 | done | 158 ms |
| `work line b1 --into notes --term=... x10` | 0 | done (10 vocabulary entries) | 173 ms |
| `work line b1 --into notes --group ... --serves keep-notes` (r1/g1) | 0 | done | 129 ms |
| same, r2/g2 | 0 | done | 134 ms |
| same, r3/g3 (find-notes) | 0 | done | 131 ms |
| same, r4/g4 (clear-notes) | 0 | done | 129 ms |
| same, r5/g5 (clear-notes) | 0 | done | 128 ms |
| `work rate b1 --value high-value --urgency high-urgency --size small` | 0 | done | 125 ms |
| `work ready b1` | 0 | done (`b1 ... ready`) | 275 ms |
| `work context paths` | 0 | returned | 79 ms |
| `spec check` (end) | 1 | failed ("1 violations, 9 warnings, 0 unresolved references, 1 file problems") | 115 ms |
| `tools check` (end) | 0 | passed | 88 ms |

## Where the files landed

After each step, `git status --short` held only `?? context.toml` (the layout file, never committed by any command;
it stayed untracked through the whole walk). Every command made one commit, as `git show --stat HEAD` showed:

- `migrate init`: `.gitignore`, `features/.gitkeep`, `specification/capabilities/.gitkeep`, `specification/index.md`,
  `specification/modules/.gitkeep`, `specification/universal.md`, `specification/vocabulary/.gitkeep`,
  `tests/scenarios/conftest.py`, `work/backlog/.gitkeep`, `work/delivery.toml`, `work/plugin-version`,
  `work/records/README.md` (12 files).
- `spec product`, `spec actor`, `spec job`, `spec subdomain`, `spec context`, `spec assign`: `work/product/product.toml`.
- `work context keep`: `work/contexts.toml`.
- the written `specification/index.md` commit: `specification/index.md`.
- `work idea`, `work shape`, `work line`, `work rate`, `work ready`: `work/backlog/b1.md`.
- the written shared words commit: `specification/vocabulary/shared.md`.

Files under the default folders `spec/` or `.shop/`: none. After every step `ls -d spec .shop` printed
`ls: cannot access 'spec': No such file or directory` and the same for `.shop`; the final directory listing holds
`features`, `specification` (`capabilities`, `modules`, `vocabulary`), `tests/scenarios`, `work` (`backlog`, `product`,
`records`), and no `spec` or `.shop`. 26 commits at the end.

## `shop work context paths`

```
spec: /tmp/tmp.p6y0s08xA1/specification
features: /tmp/tmp.p6y0s08xA1/features
tests: /tmp/tmp.p6y0s08xA1/tests
code: /tmp/tmp.p6y0s08xA1/scripts
shop: /tmp/tmp.p6y0s08xA1/work
outcome: returned
```

## The end checks

`shop spec check`, as printed (exit 1):

```
v_t19  a vocabulary entry names an element the domain model does not declare  (1)
    the person, specification/vocabulary/shared.md: the entry names actor the person, which the model does not declare
warning w_unplayed_actor  ...  (3)
warning w_unreached_sub  ...  (3)
warning w_unserved_job  ...  (3)
file: work/: the layout has no work/; run scripts/migrate
1 violations, 9 warnings, 0 unresolved references, 1 file problems
outcome: failed
```

The step 3 `spec check` printed the same lines, less the v_t19 violation (0 violations, 1 file problems).

`shop tools check` (exit 0): `== layout ==` no changed Python file under scripts, hooks or tests; `== ruff ==`,
`== vulture ==` nothing to check; `== import-linter ==` the project states no import contracts; `outcome: passed`.

## Where the docs disagree with what happened

- tutorial.md step 3 shows `shop spec check` ending `0 violations, 9 warnings, 0 unresolved references, 0 file
  problems`. Here it ended `... 1 file problems` with `file: work/: the layout has no work/; run scripts/migrate`,
  although `work/` exists and holds the shop's files (`work/backlog`, `work/product`, `work/records`, `work/contexts.toml`).
  layout.md says the `shop` entry names the shop folder and that every command gets its paths from the layout.
- tutorial.md step 3 shows the same `spec check` with no violation. After step 5 here, `spec check` reports
  `v_t19` for `specification/vocabulary/shared.md` (the model of the person's actor is on the item b1 only; the tutorial's
  step 7 applies it). The tutorial does not run `spec check` after step 5, so this is not a quoted disagreement, only
  what the run printed.
- tutorial.md's `migrate init` output lists `wrote .shop/...`, `wrote spec/...` paths, and `wrote .shop/plugin-version`
  before `features/` entries; here the moved paths printed (`wrote work/...`, `wrote specification/...`) in a different order.
  The tutorial's output has no `outcome:` line; every command here printed one.
- layout.md says a context folder with a layout file takes it; it does not say `migrate init` or any command commits
  `context.toml`. It stayed untracked (`?? context.toml`) after 26 commits.
- tutorial.md "The files" for step 3 names `.shop/product/product.toml`, `.shop/contexts.toml`, `spec/index.md`, and
  steps 4 to 6 name `.shop/backlog/b1.md`; with the layout file they were at `work/...` and `specification/...`. The
  tutorial has no note that these follow the layout; layout.md's placeholders section covers skills only.
