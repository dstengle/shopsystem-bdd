# CLAUDE.md

## Layout

This repository is a shop (decision 0170): `shop.toml` lists its one bounded context, shopfloor, in `shopfloor/`, with
its spec, features, tests and `.shop/`; the plugin installed is `shopfloor/plugin/`, only what it runs. Run `shop`
in `shopfloor/` as `python3 plugin/scripts/shop ...`. Each release, once tagged, publishes `shopfloor/plugin/` as the repository
`dstengle/shopfloor` (decisions 0171, 0172) with `python3 release/publish.py <version>` in `shopfloor/`: it splits the
folder out, pushes it to that repository's `main` with the tag and makes the release there; `python3 release/publish.py
--check` says whether that repository is behind the newest tag. Nothing is edited in that repository directly.

## Working rules

- A request's lines only propose. Write accepted lines in this context's own terms, and keep how a request is kept
  or exchanged out of every line (design-decision/requests-only-propose).
- A requirement is never edited in place. A changed one gets a new id and the old id goes to `retired:`
  (design-decision/requirements-retired-never-edited).
- A short-term direction the person gives a session is written with `shop work directive "<their words>"`, shown to every
  session while live (the live ones shown at SessionStart and passed on in every brief to an agent), and reviewed with
  `shop work promote` or `shop work drop`; nothing is kept in Claude Code's memory
  (design-decision/no-session-keeps-anything-in-claude-code-s-memory).
- A stated intention goes into the backlog in the same turn: `shop work idea` for this context's own, `shop work request` for
  an upstream's. It is never kept only in a session's memory or in a record's findings.
- Every report a session or an agent writes (an analysis, an investigation, research with recommendations) is kept
  as `shopfloor/.shop/records/<date>-<topic>.md`, supporting files in a folder of the same name, indexed in
  `shopfloor/.shop/records/README.md` and committed. `work record "<title>" --kind analysis --summary "<the index row>" --body
  <file>` writes the record file and its index row and commits them; `work record "<title>" --design --summary "<row>"
  --body <file>` a design's folder (below) and `work record "<title>" --plan --design <design> --body <file>` a plan in
  it; other supporting files are still written by hand. A committed record is never edited.
- A design-decision is written by `work decision "<title>" --summary "<one sentence>" --tier <tier> --decision
  "<text>"`, never by hand. `spec forms` names the command that writes each other file form; copy no existing file
  to learn a form.
- A design is reported as a record, under `shopfloor/.shop/records/<date>-<topic>/design.md`, in place of a skill's default
  `docs/superpowers/` path: nothing writes under `docs/superpowers/` (design-decision/final-layout). Its decisions are
  written as design-decisions, model changes and item lines. A plan is a batch's tasks; a plan file
  (`plan-*.md` beside the design) is a report.
- No artifact of the system cites a record: an item's provenance cites quotes, requests and decisions, and a
  conclusion something stands on is restated as a design-decision (design-decision/records-are-kept-never-cited).
- A plan is carried out by one fresh agent that implements every task in order, then one fresh reviewer of the whole
  branch; not an implementer and a reviewer per task, and not inside a long main session.
  A batch likewise: the session that runs `shop work batch start` dispatches one fresh agent with the batch brief it
  printed as its whole prompt, and that agent runs the batch to `awaiting-merge`.
- Read and change the shop's artifacts (items, batches, decisions, quotes, records, requirements) with the shop's own
  tools (`shop work`, `shop spec`, `shop measure`), not with `ls`, `cat` and the like; use those only for what no shop
  tool shows.
- Requirement lines are what the rest of the system stands on: when work touches spec lines or requests, weigh
  their clarity and checkability first.
- Never read another repository on this machine (another bounded context's, the product's) unless the person asks
  for it; this repository's `main` is the only reference, never a leftover worktree of earlier work.
- A session merges, releases and makes the calls itself, and keeps working while the person is away; it stops to ask
  only for a decision that is really the person's (design-decision/a-session-merges-releases-and-decides-while-the-person-is-away).
- CLAUDE.md is edited between batches, never while a batch is open (design-decision/claude-md-is-edited-only-between-batches).
- Shell invocations are plain, so execution is not stopped for a permission check: one a call where it can be,
  no inline variables a scanner cannot read, and never `cp` chained with `rm`
  (design-decision/shell-invocations-are-plain-so-no-permission-check-stops-a-session).

## Size limit

Code and test files, every tracked Python file, stay at 300 lines or fewer. `python3 plugin/scripts/shop tools size --limit 300`, run in `shopfloor/`, prints each one over it with its line count, its outcome failed when there is any (decision 0180). A change does not push a file over the limit; a file that is over it already is split by the work that names it.

## Code map

The code map, each Python file of `shopfloor/plugin/scripts/` and `shopfloor/tests/` with its concern, is [shopfloor/docs/reference/code-map.md](shopfloor/docs/reference/code-map.md).
Read it when placing or reviewing a Python file. A new concern gets a new Python file and a row there.
