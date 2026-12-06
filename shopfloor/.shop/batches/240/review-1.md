---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-240/review-1
kind: review
batch: batch-240
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/262
head: 8119590b0e69f1c1b465c55d3da54c5b32eafbad
range: fba47d6e1acbf64a7ed4484e1b51570b343d2624..8119590b0e69f1c1b465c55d3da54c5b32eafbad
result: fix-now
---

# batch-240 review 1

## Verdict

The batch builds b1151 and b1148. It builds most of b1093's lines, but one finding needs fixing first: `work take in to` refuses an item that `items#r102` covers. The runs given (size, check, features, bindings, decisions) all pass at `Head:` and at the base. Every chore commit stays inside its chore files. The size, +815 -38 over 28 files, is under the limit. The new Python file `backlog_review.py` has its row in the code map and is matched by `.shop/modules.toml`'s `scripts/backlog_*.py`.

## Findings

### f1 Important fix now: take in to refuses an item r102 covers, and names the wrong command
- item: b1093
- where: plugin/scripts/backlog_review.py:85
`items#r102` has no `While`: when the person takes in a report to an item with a shaping note, the backlog service shall keep the item that refers to the report, keep the report that refers to it, and keep the note. `take_in_to` writes the note through `backlog_note.note`, which calls `_open(item, "work annotate")` (plugin/scripts/backlog_note.py:30). So an item that is `in-batch`, `delivered`, `refused` or `withdrawn` is refused, and the note and the link are never kept. No line of the batch asks for that refusal. In this context a refusal has its own `If ... shall refuse` line, as r39 does for annotate and r85 for link report. `docs/reference/commands.md` even documents the refusal ("An item in another state is refused, named"). The refusal message also names the wrong command: `work annotate: b250 is in-batch; work annotate takes an item that is ...`, for a person who ran `work take in to`.
Fix: write the shaping note under `## Notes` for any item that exists (`backlog_note.with_note` plus a commit, without `_open`), and take the refusal sentence out of commands.md. If the refusal is wanted, it needs its own line in a new item; until that line exists the code should not refuse.

### f2 Minor observation: the list leaves out an open report whose own record names no item
- item: b1093
- where: plugin/scripts/backlog_review.py:36
`items#r97` asks for every open report that refers to no item, meaning the report's own record. `unreferred` also drops a report that some item's `reports:` names, even when the issue has no `linked` mark (`url not in named`). That is the other relation, `item.refers to`. `link` writes both sides today, so the two only differ after a failed post or a hand edit; in that case such a report never shows up for review. Separately, `listed_with_comments` asks gh for at most 200 open issues (`--limit 200`), so a repository with more open issues loses reports from the list without any message.

### f3 Minor observation: refusals and partial states no line names
- item: b1093
- where: plugin/scripts/backlog_review.py:42
Several refusals have no line: `answer` and `decline` refuse a closed report (r98, r99 and r100 say only `While a report is open`), and empty texts and a report that duplicates itself are refused too. These are edges the lines leave open, so they are hardening, not wrong answers.

There are also partial states:
- `decline` posts the comment, then closes. If the close fails, the report stays open with a decline entry, and running it again posts a second entry.
- `take_in` commits the new `idea` item, then `link` posts on the issue. If gh is unreachable at that point, an item exists with no `reports:`, and the report refers to nothing.
- `take_in_to` commits the note before linking, so it can fail the same way.

### f4 Minor observation: the docs test now accepts any word after `work list` or `work answer`
- item: b1093
- where: tests/scripts/docs_testing.py:206
`command_problem` now reads an unknown word after a parser whose subcommand is optional as a positional. That covers `work list`, `work answer` and `work take in`. So a docs line like `shop work list foo` passes the check, even though `work list` takes no positional. Only `work answer` really takes a positional (`b<n>`). Before this change no parser had an optional subcommand, so nothing that used to pass is now rejected. The check is looser only for these new parsers.

### f5 Minor drop: `work answer --help` shows only the report form
- item: b1093
- where: plugin/scripts/backlog_review.py:93
`_AnswerParser` sends `-h` to the parser that knows only the `report` subcommand. The help therefore never shows `work answer b<n> ANSWER`; only the parser's help string mentions it.
