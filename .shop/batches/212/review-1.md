---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-212/review-1
kind: review
batch: batch-212
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/233
head: e56c6ba043c6b21baf3ed58b6000c7f039573cfc
range: 8b298340cdbe48ca8ef6fe4e26a8b59d41283a0c..e56c6ba043c6b21baf3ed58b6000c7f039573cfc
result: clean
---

# batch-212 review 1

## Verdict

The batch builds all eight requirement lines of b1002 (batches#r211 to r218). `work batch advance` loops over `batch_next.poll` and runs the batch's own commands: `resume`, `done`, `review`, `brief` and `reviewed`. It stops at the first step that needs a subagent or a judgement. When a command is refused it does not run it again, and it returns that refusal with the step polled after it. Every check in `## Runs` passed at Head. The change is 945 lines against a limit of 1000. No test is weakened, `features/batches.feature` matches what `features generate --check` writes, and `scripts/batch_advance.py` is covered by the `scripts/batch_*.py` pattern in `.shop/modules.toml`. Nothing needs fixing now; three observations follow.

## Findings

### f1 Minor observation: a reply takes precedence over a stale brief, so the advance can repeat the same refusal
- item: b1002
- where: scripts/batch_advance.py:84
`action` checks `replied` before `briefed`. `replied` is true whenever a pr-reviewer transcript names the brief's path, whatever head the brief was written at.

The risk: the batch branch moves after the brief was written and after a reviewer ran on it. I checked `batch_reviewed.reviewed` (scripts/batch_reviewed.py:76). In that state it refuses with "the batch branch moved since the brief", and every later advance runs `reviewed` again and gets the same refusal. It never writes a new brief.

There is a second effect, which this change makes automatic rather than causes. After `shop work batch brief` is run again into the same `review-<k>` folder, the old transcript still names the same `brief.md` path. `review_reply.found` returns it, so the advance records the old reviewer's reply against the new head without any reviewer being dispatched.

`replied` also counts a pr-reviewer still running as a reply, because its transcript already exists. `reviewed` would then parse its latest intermediate text and refuse it.

Possible hardening:
- Count a reply only when the brief's `Head:` equals the branch head.
- Count a transcript only when it is newer than `brief.md`.

No scenario reaches this today, because the brief tells the driver to wait for the completion notice.

### f2 Minor observation: the `review change` reply is also read from a transcript, which no line names
- item: b1002
- where: scripts/batch_advance.py:528
Lines r216 to r218 condition the reply on "a findings file holds a reply". `replied` also treats a pr-reviewer transcript that names the brief as the reply. That matches what `work batch reviewed` already does (b697). Under r218's literal wording, though, a batch with a transcript and no findings file should get a review brief and `review change`, not a concluded review. This is recorded as an adapter detail of how the reply arrives; a later line could name the transcript.

### f3 Minor drop: stray spacing in the dispatch table
- item: b1002
- where: scripts/batch_cli.py:651
```
            "advance": advance,             "merged": merged, "abandon": abandon}[args.batch_cmd](args)
```
A run of spaces was left inside the dict literal. Ruff passes, so this is cosmetic only.
