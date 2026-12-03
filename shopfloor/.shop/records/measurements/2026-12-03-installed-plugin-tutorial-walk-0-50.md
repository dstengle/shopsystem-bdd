---
id: measurement/missingmass.io/shopsystem/shopsystem-bdd/2026-12-03-installed-plugin-tutorial-walk-0-50
kind: measurement
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-03
---

# Installed plugin 0.50.0: tutorial walk

Scratch root S = /tmp/claude-1000/-home-vscode-shopsystem-bdd/dc0dfb3e-56f0-4f32-91ea-d783f2af56b2/scratchpad/trial-050.
Copy C = S/plugin (`cp -r` of shopfloor/plugin alone). Trial repository R = S/repo (`git init -b main`, user.name Trial,
user.email trial@example.org, origin https://github.com/example/notes-cli.git). Every shop command was run as
`env -C R CLAUDE_PLUGIN_ROOT=C python3 C/scripts/shop ...`.

## 1. The copy

Top-level listing of C: .claude-plugin, CHANGELOG.md, LICENSE, README.md, THIRD_PARTY_NOTICES.md, agents, docs, grammar,
hooks, scripts, skills. No spec/, tests/, features/ or .shop/ at its top.

## 2. Tutorial walk (docs/tutorial.md, start through `shop work batch start`)

Every shop command that writes also printed first the line `not pushed: origin: remote: Repository not found.`
(the remote github.com/example/notes-cli does not exist; the tutorial says a command that cannot push prints
`not pushed: ...`) and ended with an `outcome: ...` line. Aside from those, the output below was as the tutorial prints.
`git push -q origin main` (tutorial steps 3 and 5, which the tutorial says fails without a repository of one's own)
exited 128: `remote: Repository not found.` / `fatal: repository 'https://github.com/example/notes-cli.git/' not found`.

| Step | Command | Output as printed | Matches tutorial |
|---|---|---|---|
| 0 | git init, remote add, `migrate init --id ... --purpose ...` | the 12 `wrote ...` lines (.gitignore, .shop/backlog/.gitkeep, .shop/delivery.toml, .shop/plugin-version, .shop/records/README.md, features/.gitkeep, spec/capabilities/.gitkeep, spec/index.md, spec/modules/.gitkeep, spec/universal.md, spec/vocabulary/.gitkeep, tests/scenarios/conftest.py); outcome: done | yes |
| 1 | `spec product example.org/notes --purpose ...` | declared the product example.org/notes | yes |
| 2 | `spec actor "the writer"` | declared the product actor the writer | yes |
| 2 | `spec job keep-notes ...` | declared the job keep-notes | yes |
| 2 | `spec job find-notes ... --needs keep-notes` | declared the job find-notes | yes |
| 2 | `spec job clear-notes ... --needs keep-notes` | declared the job clear-notes | yes |
| 3 | `spec subdomain note-keeping --type core --serves x3` | declared the subdomain note-keeping | yes |
| 3 | `spec context bounded-context/example.org/notes/notes-cli --addresses note-keeping --shop example.org/notes/shop` | declared the bounded context bounded-context/example.org/notes/notes-cli kept by example.org/notes/shop | yes |
| 3 | `spec assign` x3 | assigned the job keep-notes / find-notes / clear-notes to the bounded context bounded-context/example.org/notes/notes-cli | yes |
| 3 | `work context keep bounded-context/example.org/notes/notes-cli` | kept bounded-context/example.org/notes/notes-cli | yes |
| 3 | `work inspect` | the shop keeps every part of its configuration (outcome: passed) | yes |
| 3 | write spec/index.md as given, git add, git commit | no output | yes |
| 3 | `git push -q origin main` | exit 128, repository not found (see above) | as the tutorial warns |
| 3 | `spec check` | 3 warnings (w_unplayed_actor, w_unreached_sub, w_unserved_job, 3 entries each) then `0 violations, 9 warnings, 0 unresolved references, 0 file problems` (outcome: passed) | yes, identical text |
| 4 | `work idea "A command-line notes tool"` | b1 "A command-line notes tool" idea | yes |
| 4 | `work shape b1 --note ...` | b1 "A command-line notes tool" shaped | yes |
| 4 | `work line b1 --capability notes --narrator "the person" --module notes-cli ...` | b1 "A command-line notes tool": a new capability notes | yes |
| 5 | `work line b1 --into notes --model ...` | b1 "A command-line notes tool": model lines of notes-cli | yes |
| 5 | `work line b1 --into notes --term=... x10` | b1 "A command-line notes tool": 10 vocabulary entries of notes-cli: followed by the ten entries (tutorial shows `...`) | yes |
| 5 | write spec/vocabulary/shared.md, git add, commit | no output | yes |
| 6 | `work line b1 --into notes --group ... --serves ...` x5 | notes#r1..r5 line and notes#g1..g5 `serves` line each, texts as in tutorial | yes |
| 6 | `work rate b1 --value high-value --urgency high-urgency --size small` | b1 "A command-line notes tool" shaped | yes |
| 6 | `work ready b1` | b1 "A command-line notes tool" ready | yes |
| 7 | `work batch start` | batch-1 building: t1 b1 "A command-line notes tool" / batch brief: S/repo/.shop/worktrees/batch-1-driver/brief.md (absolute path; tutorial shows `...`) | yes |

After the start, `git ls-files --with-tree=batch-1-b1 spec features` listed features/notes.feature, spec/capabilities/notes.md,
spec/modules/notes-cli.md, spec/vocabulary/notes-cli.md, spec/vocabulary/shared.md, spec/index.md, spec/universal.md and the
.gitkeep files, as the tutorial's text on the start's commit says. No agent was dispatched.

## 3. hooks/hooks.json commands (run from R, ${CLAUDE_PLUGIN_ROOT} = C)

No command reported a non-zero exit (the tool shows an exit code only on failure).

| Event | Command | Exit | Output |
|---|---|---|---|
| SessionStart | python3 C/scripts/shop migrate status --hook | 0 | empty |
| SessionStart | python3 C/scripts/conversation_hook names | 0 | `The names of this repository's items and batches: tell the person each by its name beside its id (b3 "Fix the parser"), never by its id alone.` then a table: b1 / A command-line notes tool / in-batch; batch-1 / b1 "A command-line notes tool" / building |
| SessionStart | python3 C/scripts/conversation_hook directives | 0 | empty |
| SessionStart | python3 C/scripts/request_hook watch | 0 | empty |
| SessionStart | python3 C/scripts/tutorial_hook status | 0 | empty |
| UserPromptSubmit | python3 C/scripts/conversation_hook quote | 0 | empty (no stdin supplied) |

## 4. Links

README.md and docs/index.md links pointing outside the copy are all https links to github.com (not fetched):

- README.md:144, 173: https://github.com/dstengle/shopsystem-bdd/blob/main/shopfloor/spec/index.md
- README.md:174: https://github.com/dstengle/shopsystem-bdd/tree/main/shopfloor/spec/modules and .../shopfloor/spec/vocabulary
- docs/index.md:24: https://github.com/dstengle/shopsystem-bdd/blob/main/shopfloor/spec/capabilities/items.md
- docs/index.md:25: https://github.com/dstengle/shopsystem-bdd/blob/main/shopfloor/features/items.feature
- docs/index.md:102: https://github.com/dstengle/shopsystem-bdd/blob/main/shopfloor/docs/reference/code-map.md
- docs/index.md:112: https://github.com/dstengle/shopsystem-bdd/blob/main/shopfloor/docs/history/README.md

Whether these resolve on github was not checked (no fetch). Their form is github.com/dstengle/shopsystem-bdd, branch main, path under shopfloor/.
Relative links that leave docs/ but stay in the copy (../grammar/language.md, ../grammar/constructs.md, ../grammar/rules.md,
../grammar/packs/, ../CHANGELOG.md, README's CHANGELOG.md, LICENSE, THIRD_PARTY_NOTICES.md, docs/*.md, docs/reference/*.md):
targets listed present in the copy (grammar/ holds language.md, constructs.md, rules.md, packs; docs/ and docs/reference/ hold the named pages).
