---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-232/review-1
kind: review
batch: batch-232
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/254
head: c1fa1c2d2336b233684ffc4a076963ed4050636e
range: ae5426c92daae666970796885f588f20d0f671ba..c1fa1c2d2336b233684ffc4a076963ed4050636e
result: fix-now
---

# batch-232 review 1

## Verdict

The batch builds b1114 and b1086. Two findings must be fixed before merge. First, b1091's new code fails `tools check` at `Head:`, and it passed at the base. Second, b1089 leaves several places in upgrading.md that still tell the reader to run a `shop` command, which its title forbids. Three observations follow; none of them holds the merge.

## Findings

### f1 Important fix now: b1091's new files fail the ruff run of `tools check`
- item: b1091
- where: release/split_since.py:148
`## Runs` shows `python3 plugin/scripts/tools check --base ae5426c92` as `failed (base: passed)`, so the batch broke it. Its ruff section says:
```
release/split_since.py:148:9: SIM102 Use a single `if` statement instead of nested `if` statements
tests/release/test_publish_incremental.py:12:23: RUF100 [*] Unused `noqa` directive (non-enabled: `E402`)
tests/release/test_publish_incremental.py:13:21: RUF100 [*] Unused `noqa` directive (non-enabled: `E402`)
```
The failing line is in `Splitter.copy_or_skip`: `if identical and nonidentical:` holds a nested `if self.shop.git("rev-list", "--count", ...) != "0":`. Fix: join the two conditions into one `if`, and remove the two `# noqa: E402` comments on the `import published_git` and `import split_since` lines of the test. Then the check passes again on b1091's branch.

### f2 Important fix now: upgrading.md still tells the reader to run shop commands
- item: b1089
- where: plugin/docs/upgrading.md:603
b1089's title says the page shows "no shop command for the person to run". The item's notes say each place that tells the reader to run a shop command becomes what to say to the session. The chore check only searches for `$ shop` and ``Run `shop``, so these instructions still on the page pass it:
- line 603: "Adopt it on an item with `shop work line <item> --import base`";
- line 408: "reword each named line ... as an item with `shop work line --retires`";
- lines 693-694: "`shop work batch abandon` it and start it again after the upgrade";
- lines 712-713: "Then `shop spec --root adapters/<name> check` for each."

Each one tells the person to run a command, as the `$` lines this commit rewrote did elsewhere on the page. Fix: reword each as what to ask the session, as the rest of the page now does. For example: "ask the session to import the base pack on an item", "ask the session to abandon it", "ask the session to check each adapter spec". A mention of a command as something the session runs (for example "(`shop migrate upgrade`)") can stay.

### f3 Minor observation: the change is over the size limit
- item: -
- where: -
`## Size` gives 20 files, +753 -676: 1429 changed lines against a limit of 1000. Most of it is b1086, the rewrite of getting-started.md (about 490 lines removed), and b1089's rewrites of upgrading.md and troubleshooting.md. b1114 and b1091 together are under 450 lines.

### f4 Minor observation: a dangling link still counts as a transcript found
- item: b1114
- where: plugin/scripts/measure_batch_read.py:130
Two places count a link that cannot be opened as a transcript:
- `sessions_dir`'s test `any(directory.rglob("*.jsonl"))`;
- `measure_batch.py:149`'s `sessions_found` (`len(list(directory.rglob("*.jsonl")))`).

So a project directory whose only `.jsonl` is a dangling link is chosen as the sessions directory, and its count is reported above 0, while every transcript in it is passed over. Reproduction: a context folder's project directory holding only a dangling `agent-x.jsonl`, and the git top's holding real transcripts. `sessions_dir` picks the context folder's and the batch measures no cost. Nothing crashes, and the unreadable file is named. Hardening: count only files that `unreadable` does not name.

### f5 Minor observation: README pitch test no longer ties an output to its command
- item: b1089
- where: tests/scripts/test_readme_pitch.py:45
`follows` used to require the row `$ <command>` right before the output's rows. It now matches the output rows anywhere on the page. The page no longer shows a `$` row, so this follows the item, and the refused-line test adds a check that the ```` ```refused ```` block is on the page. The clash test, though, now only shows that the `spec logic` output appears somewhere on the page, not after the clashing lines. Recorded so it is not mistaken for an unchanged check.
