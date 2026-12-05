---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-05-backlog-review-for-new-user-experience-before-launch
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-05
---

# Backlog review for new-user experience before launch

# Backlog review for new-user experience before launch

Asked by the person on 2026-12-05 (quote: "Review the backlog for any items that would be good to take care of for new user experience. I'd like to publish this plugin next week and do some marketing for it."). Done by one research agent, read-only.

I went through all 430 open items (idea, shaped, ready, needs-input, plus the in-batch b1085), read the notes of about 45 that look relevant to new users, and skimmed `plugin/README.md`, `plugin/docs/getting-started.md`, `plugin.json`, the hooks and the latest trial records. Nothing was changed. Where I only read an item's title, I say so with "(title only)".

**Already queued** (not re-recommended): b1085, b1086, b1089, b1090, b1091, b1092, b1093, b1094, b1095, b1096, b1097, b870.

## 1. Recommended for before launch

| # | Item | Status | Size | Why it matters to a new user | Readiness |
|---|---|---|---|---|---|
| 1 | b258 work quote reads a transcript whose rows hold a line break inside a field (merge in b603, b844, b948) | idea | small | `work quote` runs in the very first shaping conversation and crashes with a `ValueError` traceback. The `strict=True` zip is still in `conversation_read.py:90`. | b258's notes name a likely cause. Needs shaping as one item. |
| 2 | b394 work batch start says before it starts when there is no remote or gh | idea | – | Found in a trial: the first batch starts, then can't publish its pull request without a remote and `gh`. | Small, needs lines. |
| 3 | b340 work batch start's pick takes under five minutes when the ready items add terms | idea | medium | A first item always adds terms. Seen 2026-11-16: the pick ran 28 minutes and was killed. | Measure today's time first, then shape. |
| 4 | b432 work batch start's pick does not crash on a stale grammar 4 context | idea | – | A crash on the first batch start that a rerun clears. A new user won't know to rerun. | Needs shaping. |
| 5 | b507 work batch start says when its run of the laid scenarios could not run | idea | – | In a new project an import error lets items be laid without a word. | Small, needs lines. |
| 6 | b393 The request pack's words a context may want are told up front, and v_t16 says what a Redefines costs | idea | – | A trial's first model hit `name`, `check` and `text` and the user renamed things by guess. The shaping-items skill now covers part of this. | Needs shaping. |
| 7 | b400 A fresh context's model knows the base kinds | idea | – | The first line needed extra model and vocabulary entries before it parsed. The `base` pack import may have fixed part of this; not verified. | Verify, then shape. |
| 8 | b395 An item's first line asks for its group's title instead of taking the item's | idea | – | The first generated scenario's title is a whole item title, and no command retitles it. | Needs lines. |
| 9 | b396 A refusal of an item named without its b names the form b<n> (merge in b304, b1037) | idea | – | `work shape 1` gets "there is no item 1". The same happens with bare batch numbers. b1097 may change ids, so coordinate. | Small, easy to shape. |
| 10 | b406 A fresh context's setup installs the analysis tools once migrate init has made it a Python project | idea | – | Setup's first output says tools are missing even though nothing is wrong. Check overlap with b1085. | Needs shaping. |
| 11 | b924 tutorial_hook check and start refuse with a message where there is no tutorial state | idea | – | `/tutorial` is an onboarding path, and today it exits 0 silently when broken. | Small. |
| 12 | b521 README.md and talking-with-claude name the four agents of decision 0113 | idea | – | The docs page still says "The three agents" (line 288). The README half no longer applies. | A trivial chore once reworded. |

## 2. Worth doing soon after launch

| Item | Status | Size | Why |
|---|---|---|---|
| b932 A stalled batch is seen by work batch status (title only) | idea | – | Recovery when a first batch silently stops |
| b1050 batch advance waits while a task's subagent runs (title only) | idea | – | Wrong "finish task" step on the first batch |
| b958 Brainstorming writes its idea as soon as its open question is known | idea | – | A person who closes the session keeps nothing |
| b959 Brainstorming asks about cases and exceptions | idea | – | The wording of the first conversation |
| b947 Product and bounded-context brainstorming skills (title only) | idea | – | Gives the "what is the product" step a guide |
| b954 / b955 Missing-tool refusals told apart from broken imports (titles only) | idea | – | Setup failures that point the right way |
| b3 Exit statuses per decision 0156 | shaped | large | Consistent outcomes, but large |
| b1065 Removing a leftover workspace never force-removes the base checkout | idea | – | Data-loss risk, though only in a rare layout |
| b1069 work directive refuses subcommand words (title only) | idea | – | A typo that records a directive |
| b253 / b916 The tour and tutorial match the example | idea | – | Docs a skeptic will cross-check |

## 3. Withdraw or merge candidates

- **b413, b414, b415**: their notes say they were fixed on main during the 0.40 trial and are kept as ideas only until b386 exists. Mark them delivered or withdrawn so no one builds them again.
- **b1074**: "Done by hand on main" by its own note. Same treatment.
- **b603, b844, b948 into b258**: all four are the same `zip()` crash in `work quote`.
- **b304 into b1037 (or into b396)**: both are about a bare batch number being refused.
- **b514 and b1008**: duplicates (both have `work batch done` run `tools check`).
- **b386 and b1070**: both are a command that records an item delivered outside a batch.
- **b908 (title only)**: b1086's notes say the step-6 bindings it fixes are being removed, so it is likely moot.

## 4. Gaps not in the backlog

1. **Platforms.** `tools_grammar.check_platform` refuses anything but Linux x86_64. macOS (Intel and Apple Silicon) and Linux arm64 users, likely a large share of Claude Code users, can't set up at all, and no open item mentions macOS. Proposed: *"The grammar tools install on macOS (arm64 and x86_64) and Linux arm64, or the README's first lines name the platforms that work and how to run the plugin elsewhere (a devcontainer)."*
2. **Marketplace pitch.** `plugin.json` describes itself as a "BDD workflow for the shopsystem harness", lists `shopsystem` and `ears` as keywords, and has no homepage or repository field. Proposed: *"plugin.json's description says in plain words what a user gets, and it names the repository and homepage."*
3. **The README's first screen.** It opens on the mechanism (controlled language, GF, the logic check). There is no line on who it is for or what you end with, no demo, and `/tutorial` isn't mentioned. Proposed: *"The README opens with who the plugin is for, what a first session ends with, and a short transcript of one, before the requirement example."*
4. **Cost and time.** Nothing tells a new user how long a first batch takes or roughly what it costs in tokens. Proposed: *"Getting started says how long and roughly how many tokens a first batch takes, from a measured trial."*
5. **The context id prompt.** Setup asks a newcomer for `bounded-context/<domain>/<path>`. Proposed: *"Setup proposes a context id and purpose from the folder and the person's words, and asks only to confirm."*
6. **Existing repositories.** Every doc assumes an empty folder; none says what happens in a repository that already has code. Proposed: *"Getting started says what setting up does in a repository that already has code, and the first item's shaping reads that code."*
7. **No end-to-end trial of the published plugin.** The 0.51.0 fresh-install trial stopped at filing b1. Proposed: *"A fresh-install trial from dstengle/shopfloor takes an empty folder to a merged first batch, and its findings are filed."*
8. **The example has no tests.** `docs/examples/notes-cli` keeps no test module, so it can't be run to green. Proposed: *"The notes example holds its step bindings and passes pytest as kept."*

## 5. Smallest credible launch set

With b1085, b1086, b1089, b1090 and b1092 landing, the launch needs: one fresh-install trial (gap 7) that ends in a merged first batch; b258, with its duplicates merged in, so the first conversation doesn't crash; b394 and b507 so the first batch doesn't fail without saying why; and a measured answer on b340. If that measurement shows the first pick taking minutes, fix it, because it will be the first impression. Add the cheap text fixes: plugin.json's description, a first README paragraph and a plain platform statement (gaps 1–3, the macOS port itself can wait), and b521. Then withdraw the already-fixed b413, b414, b415 and b1074 so a public backlog doesn't look stale. Everything else can follow, driven by real users' reports through b1092.
