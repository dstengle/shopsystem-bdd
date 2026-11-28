---
id: measurement/example.org/notes/notes-cli/2026-11-28-b906-tutorial-walk
kind: measurement
about: bounded-context/example.org/notes/notes-cli
date: 2026-11-28
---

# b906: a trial agent walks docs/tutorial.md from an empty folder

## What was run

docs/tutorial.md on main, followed step by step in a fresh empty folder,
/tmp/claude-1000/-home-vscode-shopsystem-bdd/f76b94e8-0eab-4e08-a813-d6ec2d71b9dc/scratchpad/trial-b906/, with the
plugin's scripts at /home/vscode/shopsystem-bdd/scripts/ (a wrapper named `shop` on PATH running `python3 scripts/shop`;
the plugin was not installed, the page's "install the plugin" step was not walked). Each `$ ` line was run with the
arguments shown. Each file block was written whole (copied from the page by a small extractor script). tests/scripts/
test_docs_tutorial.py and docs/examples/notes-cli were not read during the walk. At the end the folder was compared
with the example by `diff -r -x .git -x __pycache__ -x .pytest_cache`.

Two stand-ins were needed (see steps 7 and 8): a local bare git repository as `origin`, and tests/scripts/stub_gh.py as
`$SHOPSYSTEM_WORK_GH`, because https://github.com/example/notes-cli does not exist.

## Steps

| step | worked as written | notes |
|---|---|---|
| Before you start (`git init`, `git remote add`, `shop migrate init`) | No, first try failed | see failure 1; after setting a git identity the 12 `wrote ...` lines matched the page |
| 1 product | yes | printed `declared the product example.org/notes` |
| 2 actor and jobs | yes | all four outputs as shown |
| 3 context | yes | all outputs as shown; `spec/index.md` written, commit and `shop spec check` output identical to the page (9 warnings) except the push, failure 2 |
| 4 capability | yes | the three outputs as shown |
| 5 model | yes | `--model` output as shown; the `--term` run printed the 10 entries (the page shows `...`); shared.md written, committed |
| 6 lines | yes | five groups, rate, ready: all outputs as shown |
| 7 batch | yes, with a stand-in | start, resume, annotate, done, review, brief, reviewed printed as shown (the pull request URL was the stub's, https://github.com/ex/ctx/pull/1); `features/notes.feature` written by the start was identical to the page's gherkin block; pytest in the worktree printed `5 passed in 0.38s` |
| 8 merge | yes, with a stand-in | merge done by hand (below); `shop work batch merged batch-1` printed `batch-1 merged` and a summary; b1.md status `delivered` |
| 9 plays | yes | `mapped the product actor ...`, `0 violations, 0 warnings, 0 unresolved references, 0 file problems`, and the trace of clear-notes identical to the page |

## Commands that failed, with output

1. `shop migrate init --id ... --purpose ...` in the fresh folder (no git identity configured):

   ```
   migrate: git has no identity to commit the context with: ask the person for theirs and set it with git config user.name "…" and git config user.email "…"; nothing written
   ```
   exit 1. The page says nothing about a git identity. I set `git config user.name` and `user.email` in the folder and
   reran; it then worked.

2. Every command that pushes, with `origin` = https://github.com/example/notes-cli.git (a repository that does not
   exist): the `shop` commands printed `not pushed: origin: remote: Repository not found.` before their normal output
   and exited 0; `git push -q origin main` (the page's plain command) printed
   ```
   remote: Repository not found.
   fatal: repository 'https://github.com/example/notes-cli.git/' not found
   ```
   exit 128 (twice: step 3 and step 5). The page never says the GitHub repository must exist first, nor that
   the person must be signed in to git for pushing.

3. `shop work batch review batch-1` with that origin:
   ```
   work batch review: the push of batch-1 to origin failed: remote: Repository not found.
   ```
   exit 1. Not a command of the page's fault alone: it needs a real repository and a working `gh`.

4. My own slip, recorded as run: `git -C .shop/worktrees/batch-1-t1 add -A` after a `cd` into the worktree and back by
   the wrong number of levels printed `fatal: cannot change to '.shop/worktrees/batch-1-t1': No such file or directory`,
   and `shop work batch done batch-1 t1` then printed `work: there is no batch batch-1 in .shop/batches/` (exit 1).
   Rerun from the folder root, both worked. Not a page fault, except that the page's commands use paths relative to
   the folder root without saying so.

## Where the page expects an agent's work

- Step 7: I did what the page says: wrote the five files (notes.py, spec/adapters/cli.toml, tests/scenarios/test_notes.py,
  spec/capabilities/notes.md, spec/model/notes-cli.md, spec/moves.json: six files), ran `shop spec --root
  .shop/worktrees/batch-1-t1 annotate` (`annotated spec/adapters/cli.toml`), committed, `batch done`, wrote
  findings.md for the reviewer.
- The page's file blocks for the worktree are given before the worktree's commands (`batch resume` creates
  `.shop/worktrees/batch-1-t1`); I wrote the files after `resume`. Writing `findings.md` to
  `.shop/worktrees/batch-1-review-1/` before `batch review` made the directory exist before the command that creates it;
  I removed it and wrote it after `batch brief`, which printed that path.
- Step 8: the page says "merge it" on GitHub; with the stand-ins I ran `git fetch`, `git merge --no-ff origin/batch-1`,
  `git push origin main` and wrote the stub's state file (`MERGED`, with the merge commit's oid) before
  `shop work batch merged batch-1`. The page gives no way to do this without GitHub.

## Comparison with docs/examples/notes-cli

`diff -r -x .git -x __pycache__ -x .pytest_cache docs/examples/notes-cli <folder>` printed:

```
Only in .: .gitignore
Only in ./.shop: backlog
Only in ./.shop: batches
Only in ./.shop: delivery.toml
Only in ./.shop: plugin-version
Only in ./.shop: records
Only in ./.shop: worktrees
Only in /home/vscode/shopsystem-bdd/docs/examples/notes-cli: README.md
Only in ./features: .gitkeep
Only in ./spec/capabilities: .gitkeep
Only in ./spec/model: .gitkeep
Only in ./spec: universal.md
Only in ./spec/vocabulary: .gitkeep
Only in .: tests
```

No file present in both differed: `notes.py`, `features/notes.feature`, `spec/index.md`, `spec/capabilities/notes.md`,
`spec/model/notes-cli.md`, `spec/vocabulary/*.md`, `spec/adapters/cli.toml`, `spec/moves.json` and
`.shop/product/product.toml` are byte-identical to the example's. The only-in-folder entries: the shop's own files
(.gitignore, .shop/*), `.gitkeep`s, `spec/universal.md`, and `tests/` (conftest.py and test_notes.py). The only-in-example
entry is its README.md. The page's "Where you are" says `spec/`, `features/`, `notes.py` and `product.toml` are the
example's "file for file": `spec/universal.md` and the `.gitkeep`s are in the folder but not in the example, and
`tests/scenarios/` is not named by that sentence.

State at the end: git worktree list shows only the main checkout; `.shop/worktrees/` empty; the local branch `batch-1`
still exists (`git branch`: `batch-1`, `main`); `.shop/batches/1/` holds plan.md and review-1.md. `shop work batch resume
batch-1` after the merge printed `work batch resume: batch-1 is merged; work batch resume takes a batch that is building`.

## Passages unclear, wrong or assuming knowledge

- "Before you start" says install the plugin and restart, but the page never says how a person runs `shop` (the line
  "Commands are written as `shop ...`" links to reference/commands.md; the plugin's scripts are not on PATH, so
  `shop` was not found by `which shop`). A reader who skips the link cannot run any `$ ` line. The page also says the
  person never types the commands, so it is unclear whether a reader is meant to run them.
- No git identity is mentioned (failure 1).
- No mention that the GitHub repository https://github.com/example/notes-cli must exist, and that the person's git must be
  able to push to it, before step 3's push and before step 7's `batch review` (failures 2 and 3). Nothing says what `not
  pushed: origin: ...` means or that it is harmless on a step before the PR.
- Step 3, step 5, step 6: "the session writes the file and commits it" and the `spec/vocabulary/shared.md` block: a
  reader walking by hand must create the file with that exact content; the page says so only in comments invisible when
  rendered (the `tutorial: file` HTML comment). The visible text does not give the path for `spec/index.md`
  ("gives the context's index") beyond the files list.
- Step 5 `--term` output is shown as `...` so a reader cannot check what to expect.
- Step 7: the worktree's files are shown as code blocks with no visible path next to them (the path is only in the HTML
  comment); the prose names `notes.py`, `spec/adapters/cli.toml` and `tests/scenarios/test_notes.py` but `spec/moves.json`
  and the model file are named only in prose. The `spec/index.md`-style "You write" instruction is not present for a
  hand-walking reader: the step is described as the agent's work, which a reader cannot do without the page's blocks.
- Step 7: `batch brief` is shown as printing a path, then "the reviewer's reply is saved as the findings file", but the
  page never gives the findings path as a visible text; it is in the comment only. The `batch review` URL is shown
  as `https://github.com/.../pull/1`; the real one depends on the remote.
- Step 8: "merge it" on GitHub; no way to walk it without a real GitHub pull request. The page does not say that the
  local checkout must pull main before `batch merged`, nor whether `batch merged` does it. With my local merge done first
  it printed `batch-1 merged`.
- Step 8: "the batch's worktrees and branches are cleaned up": the local `batch-1` branch remained after `merged` (the
  worktree and `batch-1-b1` were gone).
- Step 7's `batch summary` prints `cost: $0.00` and zero tokens here (no agent ran); the page shows `...`.
- Where you are: "file for file" is not exactly true (see the comparison).
