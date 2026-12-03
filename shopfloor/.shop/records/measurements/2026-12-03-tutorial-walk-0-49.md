---
id: measurement/missingmass.io/shopsystem/shopsystem-bdd/2026-12-03-tutorial-walk-0-49
kind: measurement
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-03
---

# The tutorial walked on a fresh fixture, release candidate 0.49.0

## What was run, on what

`/home/vscode/shopsystem-bdd/docs/tutorial.md` followed command by command, from "Before you start" through step 6 and step 7 as far as `shop work batch start`, in a new empty directory made with `mktemp -d` outside the repository (`/tmp/tmp.H5qMRCwbe0`). `shop` was run as `python3 /home/vscode/shopsystem-bdd/scripts/shop ...` through a one-line sh wrapper named `shop` on PATH. `GH_TOKEN` unset. `GIT_TERMINAL_PROMPT=0`. Each command was run by a script that timed it (wall time in milliseconds, whole process) and captured stdout and stderr together; the "exit" and "wall" lines below are the harness's, the rest is what the command printed. The tutorial's own example values were used, including the remote `https://github.com/example/notes-cli.git` (added as the tutorial says; it does not exist).

Steps that need a remote or agents, skipped:
- Step "Before you start", "A GitHub repository of your own ... `gh` logged in": no remote; not done.
- `git push -q origin main` (step 3 and step 5, twice): run, failed (exit 128), see the log.
- Step 7 after `shop work batch start`: `shop work batch resume`, the agent's files, `shop work batch done`, `review`, `brief`, `reviewed` (need the agent and the pull request on GitHub), and steps 8 and 9 (merge): not run. The `shop spec --root ... annotate` line also not run.
- The tutorial's "`shop work quote`" is stated there as not run.

## Results per command

Every `shop` command that commits printed `not pushed: origin: remote: Repository not found.` first (the tutorial says in "Before you start" that a command that can't push keeps its commit and prints `not pushed: ...`; the replayed outputs in the tutorial do not show it). Every `shop` command also printed a last line `outcome: done` (or `outcome: passed` for `spec check` and `work inspect`, `outcome: refused` and `outcome: failed` in the first attempt below), which none of the tutorial's printed outputs show.

| command (tutorial's) | exit | outcome line | wall ms | printed what the tutorial prints |
|---|---|---|---|---|
| git init -q -b main | 0 | none | 4 | yes (nothing) |
| git remote add origin ... | 0 | none | 2 | yes (nothing) |
| shop migrate init ... | 0 | outcome: done | 316 | the twelve `wrote ...` lines match in order; extra first line `not pushed: ...`, extra last line `outcome: done` |
| shop spec product | 0 | outcome: done | 254 | `declared the product example.org/notes` matches; extras as above |
| shop spec actor | 0 | outcome: done | 266 | matches; extras |
| shop spec job keep-notes | 0 | outcome: done | 255 | matches; extras |
| shop spec job find-notes | 0 | outcome: done | 256 | matches; extras |
| shop spec job clear-notes | 0 | outcome: done | 257 | matches; extras |
| shop spec subdomain | 0 | outcome: done | 251 | matches; extras |
| shop spec context | 0 | outcome: done | 304 | matches; extras |
| shop spec assign (3) | 0 | outcome: done | 303, 302, 296 | match; extras |
| shop work context keep | 0 | outcome: done | 318 | `kept bounded-context/example.org/notes/notes-cli` matches; extras |
| shop work inspect | 0 | outcome: passed | 140 | `the shop keeps every part of its configuration` matches; extra `outcome: passed` |
| spec/index.md written (heredoc), git add, git commit | 0 | none | 3, 4 | yes |
| git push -q origin main (step 3) | 128 | none | 174 | tutorial prints nothing; printed `remote: Repository not found.` and `fatal: repository 'https://github.com/example/notes-cli.git/' not found` (no remote, expected) |
| shop spec check | 0 | outcome: passed | 160 | the three warning groups and `0 violations, 9 warnings, 0 unresolved references, 0 file problems` match; extra `outcome: passed` |
| shop work idea | 0 | outcome: done | 279 | `b1 "A command-line notes tool" idea` matches; extras |
| shop work shape | 0 | outcome: done | 290 | matches; extras |
| shop work line --capability | 0 | outcome: done | 292 | matches; extras |
| shop work line --model | 0 | outcome: done | 312 | matches; extras |
| shop work line --term=... | 0 | outcome: done | 324 | the tutorial shows `b1 "A command-line notes tool": 10 vocabulary entries of notes-cli:` then `...`; the run printed that line then the ten entries, indented two spaces, each beginning `  - **`; extras |
| spec/vocabulary/shared.md written, git add, git commit | 0 | none | 4, 5 | yes |
| git push -q origin main (step 5) | 128 | none | 136 | as the first push |
| shop work line --group (5) | 0 | outcome: done | 279, 292, 283, 284, 298 | each prints its `notes#rN ...` and `notes#gN serves ...` lines as the tutorial; extras |
| shop work rate | 0 | outcome: done | 291 | `b1 "A command-line notes tool" shaped` matches; extras |
| shop work ready b1 | 0 | outcome: done | 452 | `b1 "A command-line notes tool" ready` matches; extras |
| shop work batch start | 0 | outcome: done | 805 | `batch-1 building: t1 b1 "A command-line notes tool"` matches; `batch brief:` line printed an absolute path, `/tmp/tmp.H5qMRCwbe0/.shop/worktrees/batch-1-driver/brief.md`, where the tutorial shows `.../.shop/worktrees/batch-1-driver/brief.md` (a cut path); extras |

After `shop work batch start` (checked by listing, not by the tutorial's commands): the worktree `.shop/worktrees/batch-1-t1` already existed, on branch `batch-1-b1`, holding `spec/capabilities/notes.md` (`unbuilt: [r1, r2, r3, r4, r5]`), `spec/modules/notes-cli.md`, `spec/vocabulary/notes-cli.md`, `spec/vocabulary/shared.md` and `features/notes.feature` (32 lines, first scenario text as the tutorial's). The tutorial says of this worktree: "The driver gives the task its worktree, and the task's agent builds the item there" (shown after `shop work batch resume batch-1`); `.shop/worktrees/batch-1-driver` also existed.

## First attempt without a git identity

The first run was in a fresh fixture with no git identity set in this environment (the tutorial's "Before you start" asks for `git config --global`; not done, to leave the machine's config alone; the second run supplied it with the `GIT_AUTHOR_*` and `GIT_COMMITTER_*` environment variables). Printed, as run:

- `shop migrate init ...` exit 1, 136 ms: `migrate: git has no identity to commit the context with: ask the person for theirs and set it with git config user.name "…" and git config user.email "…"; nothing written` then `outcome: refused`.
- `shop spec product ...` exit 1, 96 ms: `spec: git commit failed in the repository /tmp/tmp.vdJNKej37c: Author identity unknown` then `outcome: refused`.
- `shop work context keep ...` exit 1, 116 ms: `work: git commit failed in the repository /tmp/tmp.vdJNKej37c: Author identity unknown` then `outcome: refused`.
- `shop work inspect` exit 1, 108 ms: two `failed:` lines (no bounded context kept; no `.shop/plugin-version`) then `outcome: failed`.

Both runs' fixtures were then discarded; the numbers in the table are the second run's.

## Places the tutorial left me unsure what to type next

- "Before you start": `shop` "is not on your `PATH`; to walk the page by hand, first make the alias `shop` as [how the commands are run] says." The page itself gives no command; I made an sh wrapper on PATH rather than a shell alias (an alias is not seen by a script).
- "Before you start": the git identity is given as `git config --global ...` with "Your Name" and `you@example.org`; no example values of the tutorial's own to use, so I used a name and address of my own, by environment variables.
- Step 3, "Then it gives the context's index its short title, `notes`... the session writes the file, `spec/index.md`, and commits it": the file's whole text is in a code block and `git add`, `git commit`, `git push` follow; I wrote the block to the path with a heredoc (the tutorial says no command writes it).
- Step 3, `git push -q origin main`, and step 5's: with no remote, the tutorial's "the `git push` of steps 3 and 5 fails" holds; it does not say whether to go on, and I went on.
- Step 5, the second `shop work line` (the terms): written as `--term="- **the notes service** ..."` ten times in one line; copied as is. The tutorial's output shows `...` where the run printed ten lines.
- Step 5, the model block: the `--model` argument spans lines and its continuation lines are indented two spaces in the page; typed as shown, with the blank lines.
- Step 7, "Readying an item is the decision to build it, so the session starts a batch without asking. If it doesn't, **you say:** Build what's ready." In the fixture no session did; I ran `shop work batch start` from the next code block.
- Step 7: after `shop work batch start` the next shown command is `shop work batch resume batch-1`, "The driver gives the task its worktree"; the worktree had been made already by `start`, so I was unsure whether `resume` was to be run by me; not run (it is the driver's, with agents).

## The full run log (second run; commands printed with their quoting removed by the harness's echo of `$*`)

```
### $ git init -q -b main
### exit=0 wall=4 ms

### $ git remote add origin https://github.com/example/notes-cli.git
### exit=0 wall=2 ms

### $ shop migrate init --id bounded-context/example.org/notes/notes-cli --purpose A command-line tool that keeps short notes: the person adds a note, lists them and removes one. It is not an editor and not a sync service.
not pushed: origin: remote: Repository not found.
wrote .gitignore
wrote .shop/backlog/.gitkeep
wrote .shop/delivery.toml
wrote .shop/plugin-version
wrote .shop/records/README.md
wrote features/.gitkeep
wrote spec/capabilities/.gitkeep
wrote spec/index.md
wrote spec/modules/.gitkeep
wrote spec/universal.md
wrote spec/vocabulary/.gitkeep
wrote tests/scenarios/conftest.py
outcome: done
### exit=0 wall=316 ms

### $ shop spec product example.org/notes --purpose Keep a writer's passing thoughts at hand.
not pushed: origin: remote: Repository not found.
declared the product example.org/notes
outcome: done
### exit=0 wall=254 ms

### $ shop spec actor the writer
not pushed: origin: remote: Repository not found.
declared the product actor the writer
outcome: done
### exit=0 wall=266 ms

### $ shop spec job keep-notes --actor the writer --statement When a thought comes up, the writer wants to note it down, so they can find it later.
not pushed: origin: remote: Repository not found.
declared the job keep-notes
outcome: done
### exit=0 wall=255 ms

### $ shop spec job find-notes --actor the writer --statement When the writer sits down to write, the writer wants to see every note they kept, so they can pick one up. --needs keep-notes
not pushed: origin: remote: Repository not found.
declared the job find-notes
outcome: done
### exit=0 wall=256 ms

### $ shop spec job clear-notes --actor the writer --statement When a note is done with, the writer wants to remove it, so they can keep the list short. --needs keep-notes
not pushed: origin: remote: Repository not found.
declared the job clear-notes
outcome: done
### exit=0 wall=257 ms

### $ shop spec subdomain note-keeping --type core --serves keep-notes --serves find-notes --serves clear-notes
not pushed: origin: remote: Repository not found.
declared the subdomain note-keeping
outcome: done
### exit=0 wall=251 ms

### $ shop spec context bounded-context/example.org/notes/notes-cli --addresses note-keeping --shop example.org/notes/shop
not pushed: origin: remote: Repository not found.
declared the bounded context bounded-context/example.org/notes/notes-cli kept by example.org/notes/shop
outcome: done
### exit=0 wall=304 ms

### $ shop spec assign keep-notes --to bounded-context/example.org/notes/notes-cli
not pushed: origin: remote: Repository not found.
assigned the job keep-notes to the bounded context bounded-context/example.org/notes/notes-cli
outcome: done
### exit=0 wall=303 ms

### $ shop spec assign find-notes --to bounded-context/example.org/notes/notes-cli
not pushed: origin: remote: Repository not found.
assigned the job find-notes to the bounded context bounded-context/example.org/notes/notes-cli
outcome: done
### exit=0 wall=302 ms

### $ shop spec assign clear-notes --to bounded-context/example.org/notes/notes-cli
not pushed: origin: remote: Repository not found.
assigned the job clear-notes to the bounded context bounded-context/example.org/notes/notes-cli
outcome: done
### exit=0 wall=296 ms

### $ shop work context keep bounded-context/example.org/notes/notes-cli
not pushed: origin: remote: Repository not found.
kept bounded-context/example.org/notes/notes-cli
outcome: done
### exit=0 wall=318 ms

### $ shop work inspect
the shop keeps every part of its configuration
outcome: passed
### exit=0 wall=140 ms

### $ git add spec/index.md
### exit=0 wall=3 ms

### $ git commit -q -m The notes context: its title and the request pack
### exit=0 wall=4 ms

### $ git push -q origin main
remote: Repository not found.
fatal: repository 'https://github.com/example/notes-cli.git/' not found
### exit=128 wall=174 ms

### $ shop spec check
warning w_unplayed_actor  a product actor of a job held here that no actor of this bounded context plays  (3)
    clear-notes, the writer
    find-notes, the writer
    keep-notes, the writer
warning w_unreached_sub  a subdomain of a job held here whose trace reaches no bounded context that addresses it  (3)
    clear-notes, note-keeping
    find-notes, note-keeping
    keep-notes, note-keeping
warning w_unserved_job  a job nothing serves  (3)
    job/example.org/notes/notes-cli/clear-notes
    job/example.org/notes/notes-cli/find-notes
    job/example.org/notes/notes-cli/keep-notes
0 violations, 9 warnings, 0 unresolved references, 0 file problems
outcome: passed
### exit=0 wall=160 ms

### $ shop work idea A command-line notes tool
not pushed: origin: remote: Repository not found.
b1 "A command-line notes tool" idea
outcome: done
### exit=0 wall=279 ms

### $ shop work shape b1 --note the person adds a note with a title and a tag, lists the notes and removes one; a note without a title is refused, and a removed note is not removed again
not pushed: origin: remote: Repository not found.
b1 "A command-line notes tool" shaped
outcome: done
### exit=0 wall=290 ms

### $ shop work line b1 --capability notes --narrator the person --module notes-cli Adding, listing and removing notes.
not pushed: origin: remote: Repository not found.
b1 "A command-line notes tool": a new capability notes
outcome: done
### exit=0 wall=292 ms

### $ shop work line b1 --into notes --model object note
  attributes: title (text); status: kept | removed
  lifecycle status: kept → removed
  relations: under → tag (many)

object tag

service notes
  operation add(title, tag)  outcomes: done → the note | refused: no title
  operation list()  outcomes: returned → every note
  operation remove(note)  outcomes: done

actor the person kind of agent
not pushed: origin: remote: Repository not found.
b1 "A command-line notes tool": model lines of notes-cli
outcome: done
### exit=0 wall=312 ms

### $ shop work line b1 --into notes --term=- **the notes service** (proper noun) → service notes. What answers the person's requests about notes. --term=- **note** (noun) → object note. One short text the person keeps, with a title. --term=- **tag** (noun) → object tag. A word the person files a note under. --term=- **title** (attribute) → attribute note.title. The one line that names a note. --term=- **status** (attribute) → attribute note.status. Whether a note is kept or removed. --term=- **kept** (adjective) → value note.status kept. --term=- **removed** (adjective) → value note.status removed. --term=- **add** (verb, action) → operation notes.add. Forms: adds, added. Frame: <actor> adds <note>. --term=- **list** (verb, action) → operation notes.list. Forms: lists, listed. Frame: <actor> lists the notes. --term=- **remove** (verb, action) → operation notes.remove. Forms: removes, removed. Frame: <actor> removes <note>.
not pushed: origin: remote: Repository not found.
b1 "A command-line notes tool": 10 vocabulary entries of notes-cli:
  - **the notes service** (proper noun) → service notes. What answers the person's requests about notes.
  - **note** (noun) → object note. One short text the person keeps, with a title.
  - **tag** (noun) → object tag. A word the person files a note under.
  - **title** (attribute) → attribute note.title. The one line that names a note.
  - **status** (attribute) → attribute note.status. Whether a note is kept or removed.
  - **kept** (adjective) → value note.status kept.
  - **removed** (adjective) → value note.status removed.
  - **add** (verb, action) → operation notes.add. Forms: adds, added. Frame: <actor> adds <note>.
  - **list** (verb, action) → operation notes.list. Forms: lists, listed. Frame: <actor> lists the notes.
  - **remove** (verb, action) → operation notes.remove. Forms: removes, removed. Frame: <actor> removes <note>.
outcome: done
### exit=0 wall=324 ms

### $ git add spec/vocabulary/shared.md
### exit=0 wall=4 ms

### $ git commit -q -m The shared words: the person
### exit=0 wall=5 ms

### $ git push -q origin main
remote: Repository not found.
fatal: repository 'https://github.com/example/notes-cli.git/' not found
### exit=128 wall=136 ms

### $ shop work line b1 --into notes --group A note added with a title and a tag is kept When the person adds a note with a title and a tag, the notes service shall keep the note under the tag. --serves keep-notes
not pushed: origin: remote: Repository not found.
b1 "A command-line notes tool": notes#r1 When the person adds a note with a title and a tag, the notes service shall keep the note under the tag.
b1 "A command-line notes tool": notes#g1 serves keep-notes
outcome: done
### exit=0 wall=279 ms

### $ shop work line b1 --into notes --group A note added without a title is refused If the person adds a note without a title, then the notes service shall refuse the request and name the title. --serves keep-notes
not pushed: origin: remote: Repository not found.
b1 "A command-line notes tool": notes#r2 If the person adds a note without a title, then the notes service shall refuse the request and name the title.
b1 "A command-line notes tool": notes#g2 serves keep-notes
outcome: done
### exit=0 wall=292 ms

### $ shop work line b1 --into notes --group Listing the notes returns every note When the person lists the notes, the notes service shall return every note. --serves find-notes
not pushed: origin: remote: Repository not found.
b1 "A command-line notes tool": notes#r3 When the person lists the notes, the notes service shall return every note.
b1 "A command-line notes tool": notes#g3 serves find-notes
outcome: done
### exit=0 wall=283 ms

### $ shop work line b1 --into notes --group Removing a note sets its status to removed When the person removes a note, the notes service shall set the status of the note to `removed`. --serves clear-notes
not pushed: origin: remote: Repository not found.
b1 "A command-line notes tool": notes#r4 When the person removes a note, the notes service shall set the status of the note to `removed`.
b1 "A command-line notes tool": notes#g4 serves clear-notes
outcome: done
### exit=0 wall=284 ms

### $ shop work line b1 --into notes --group A removed note is not removed again If the person removes a note whose status is `removed`, then the notes service shall refuse the request. --serves clear-notes
not pushed: origin: remote: Repository not found.
b1 "A command-line notes tool": notes#r5 If the person removes a note whose status is `removed`, then the notes service shall refuse the request.
b1 "A command-line notes tool": notes#g5 serves clear-notes
outcome: done
### exit=0 wall=298 ms

### $ shop work rate b1 --value high-value --urgency high-urgency --size small
not pushed: origin: remote: Repository not found.
b1 "A command-line notes tool" shaped
outcome: done
### exit=0 wall=291 ms

### $ shop work ready b1
not pushed: origin: remote: Repository not found.
b1 "A command-line notes tool" ready
outcome: done
### exit=0 wall=452 ms

### $ shop work batch start
not pushed: origin: remote: Repository not found.
batch-1 building: t1 b1 "A command-line notes tool"
batch brief: /tmp/tmp.H5qMRCwbe0/.shop/worktrees/batch-1-driver/brief.md
outcome: done
### exit=0 wall=805 ms

```
