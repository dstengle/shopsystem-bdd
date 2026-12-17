---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-461/review-1
kind: review
batch: batch-461
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/499
head: b2002921af3e615326d366f84aca5e8fa6230cc0
range: bab4d896796efae6b3851b3b5c16abd3443d885d..b2002921af3e615326d366f84aca5e8fa6230cc0
result: clean
---

# batch-461 review 1

## Verdict

The batch builds every requirement line of i1689. The transactions port and its file-mailbox adapter open a transaction and read its state (r1, r2). product_run opens the transaction for the slice's use case name and bounded context, then reads its state again while it is `open` or `accepted`. Once it is `delivered` the run closes the slice, keeping the resolution, and completes. A `countered` or `withdrawn` transaction refuses the run and names the slice and the status (r125-r133). A slice is declared `open` (r134), and `spec mark slice` marks the slice and then runs it (r135). Retiring r118 and r122 for r134 and r135 matches the item's `retires:`, and the feature files are the generated ones (`features generate --check` passed). The layout.py edits only compress existing code so the file stays at 300 lines; behaviour is unchanged. Renaming product_store's `_shop` to `shop_of` leaves no caller of the old name. No finding holds the merge. The observations below cover what the run leaves behind: untracked mailbox files, a refused outcome after a commit, re-runs and an endless wait.

## Findings

### f1 Important observation: the mailbox files a run writes are left untracked in the shop and then block `migrate`
- item: i1689
- where: plugin/scripts/transactions_mailbox.py:6
The adapter writes each message to `<shop>/.shop/mailboxes/<context>/<transaction>/<n>-<type>.json` and, as its docstring says, commits none of them. The repository's `.gitignore` does not cover `.shop/mailboxes/`; it ignores only `__pycache__/`, `*.pyc`, `.pytest_cache/`, `.superpowers/`, `shopfloor/.shop/scratch/` and `shopfloor/.shop/worktrees/`. So after any `shop spec mark slice` the shop's top level holds untracked files. I checked one consumer of that state: `upgrades/migrate_upgrade.py:220` calls `uncommitted(root)`, which is `git status --porcelain --untracked-files=all`. It refuses with "it could not start from a tree with an uncommitted change" until the person commits or deletes the mailbox, which loses the transaction's thread. No line asks whether a thread is kept or not. Either ignore the mailboxes folder or commit each message the way the product file is committed, and record the choice as the adapter's decision (decision 0124).

### f2 Minor observation: `spec mark slice` ends refused after it has committed the mark and opened a transaction
- item: i1689
- where: plugin/scripts/product_mark_cli.py:20
`cmd_mark` commits the mark and then calls `product_run.run`. A countered or withdrawn transaction raises `Refused`, so the mark command itself ends with the outcome `refused`. By then the mark commit has landed and the transaction's thread exists. r132 and r133 refuse the request to run the slice, while r135 has the mark request complete. Decision 0178's guarantee that a refused command changes nothing is also broken for this command. No scenario covers the countered path through the command line: g132 and g133 run product_run in-process, and g135 covers only the delivered path. To keep the meaning clear, the command could report the run's refusal as the run's own and still complete the mark.

### f3 Minor observation: a slice that is already marked or closed opens a new transaction each time it is marked
- item: i1689
- where: plugin/scripts/product_mark_cli.py:19
`cmd_mark` runs the slice every time, whatever the slice's status. Marking a `closed` slice again opens transaction `<slice>-2` and later closes the slice again, writing over the kept resolution. No line names a closed slice being marked, so this is an edge case left open. Separately, no upstream answers today: the context run is i1688. So `shop spec mark slice` reads the state once a minute and never returns. That is what r127 asks for, but a session running the command blocks indefinitely, and the CHANGELOG entry does not mention it.

### f4 Minor observation: the adapter takes any `answer` as the transaction's status, and the run refuses a status outside the port's
- item: i1689
- where: plugin/scripts/transactions_mailbox.py:16
`STATUS_OF["response"]` returns the message's `answer` unchecked, so a reply with `"answer": "rejected"` gives a status outside `transactions_port.STATUSES`. `product_run.run` then refuses with `status not in WAITING`, a refusal no line asks for. This is hardening: the adapter should map only `accepted` and `countered`, and the port should refuse anything else.

### f5 Minor observation: the `SENSES` guard is raised from 560 to 680
- item: i1689
- where: tests/scripts/test_grammar4_guards.py:73
A guard ceiling went up by 120. The docstring explains the rise: two more `status` attribute entries of one word give 2A(A-1) of that word's own pairs. Raising `FUNS_PER_KIND` earlier followed the same pattern, so this reads as a documented recalibration rather than a weakened test. Still, the growth is quadratic in the attribute entries of one word, which is the kind of blow-up this guard exists to catch. Each further `status` attribute will need another raise.

### f6 Minor observation: the change is over the size limit
- item: i1689
- where: -
29 files, +1022 -100, against a limit of 1000 changed lines. One item makes up all of it: the new transactions port and its adapter, the run, their scenario handlers, and the regenerated features and grammar corpus.
