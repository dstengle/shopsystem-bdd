---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-372/review-1
kind: review
batch: batch-372
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/393
head: 9d30cf34ad3c438aad22a48546c74363c28d118a
range: d80419b509bf7499533e46ce5f3fd80481cca390..9d30cf34ad3c438aad22a48546c74363c28d118a
result: fix-now
---

# batch-372 review 1

## Verdict

The roles, the batch driver and the kept run log are built. Three findings need fixing before the merge: `measure compare` loses a row, an agent that timed out is still a digression, and review waits are wrong when reviews and review node runs do not match one to one.

## Findings

### f1 Important fix now: measure compare loses its cache-read tokens row
- item: i1474
- where: shopfloor/plugin/scripts/measure_batch_show.py:12
The change puts `("batch driver", "batch_driver")` first in `TOTALS`. `_rows`, at line 117 of the same file, takes the three token rows by position:

```python
out += [(name, tokens.get(key), tokens.get(key)) for name, key in TOTALS[3:6]]
```

Before the change, `TOTALS[3:6]` was output, new input and cache-read tokens. Now it is waiting for merge, output and new input tokens. So `shop measure compare batch-a batch-b` prints a `waiting for merge` row that is always empty (the key is not in `tokens`) and no longer prints `cache-read tokens` at all. This happens for every pair of batches, whichever driver ran them. No line asks for it, and decisions 0016 and 0079 rest on this comparison.

Fix: take the token rows by key (`measure_cost.KINDS`, or a named tuple of the three), not by a slice. Add a test that `compare` prints the cache-read tokens row with its figures.

### f2 Important fix now: an agent that timed out is measured as a digression and in no role
- item: i1474
- where: shopfloor/plugin/scripts/measure_batch_graph.py:29
r18 to r22 put every node run of the named operation in its role, and r23 says no node run of the run log is returned as a digression. The risk I checked was an agent's node run whose log entry has no session.

- `langgraph_nodes.run_agent` returns `reply("broken", "timed out")` after 3600 seconds, and a broken reply when the output is no JSON. Both leave `session` null.
- Adapter decision 0014 says the same: "An agent that timed out or printed no final result has null `tokens`, `permission denials` and `session`".
- The entry is still written, with its operation, such as `implementers.build`.

`Runs` skips an entry with no session, so that agent's transcript is in no role. Its requests have no `agent` and are inside the window, so `split` returns them as a digression. An hour of a build is then left out of the batch's cost and reported as other work. The item's note that a null session is always a script command does not hold here.

Fix: give the agent its session id before it starts (`claude -p --session-id <uuid>`) and log that id when no final result names one. Update adapter decision 0014's statement by a new decision, and the provider contract if it needs the option. Test a node run that timed out: it is in its role and is no digression.

### f3 Important fix now: a review's wait is read from the wrong session when reviews and review node runs do not match one to one
- item: i1474
- where: shopfloor/plugin/scripts/measure_batch_startup.py:104
With a run log, `review_waits` takes review k's reviewer to be the k-th review node run, and no longer looks at the dispatch described `<batch> review <k>`. measurement r14 returns the duration of every review wait, and the item's notes say review waits stay r14's and that the batch workflow may carry on a batch after the graph. Three cases go wrong:

- The graph stops and the workflow runs a later review. `runs.reviews` is too short, so the wait is `None`. The base code found it by the dispatch's description.
- The workflow ran review 1 and the graph ran review 2. Review 1 is given review 2's session, whose last request is after review 1's record, so the wait is negative. Review 2 gets `None`.
- A review node run ended broken with a session (`is_error`) and was run again. Both sessions are in `runs.reviews`, so review 1's wait is measured from the failed run, and every later review is one off.

Fix: for each review, use the dispatch described `<batch> review <k>` when there is one. Otherwise use the review node run's session with the latest last request at or before that review's record. Test a carried-on batch and a review run again.

### f4 Important observation: the graph's agents can hide the sessions at the shop's root from the measurement
- item: i1474
- where: shopfloor/plugin/scripts/measure_batch_read.py:133
The risk I checked was which project directory the transcripts are read from. The graph runs its agents with the context folder as working directory (`cwd=CONTEXT`, set from `lay.folder` in `langgraph_source.py`), so their transcripts go to the context folder's project directory. `sessions_dir` reads that directory alone as soon as it holds one transcript, and reads the git top's only when it holds none.

- Where sessions run at the shop's root (the case b1077 handles), a graph-run batch is measured without its starting session: its start-up is 0 and the root's digressions are missing.
- Every later batch the workflow runs from the root is then read from the context folder's directory too, so its own sessions are not found.
- The summary's "no main session in the window" hint does not show for a graph-run batch, because a node run's session has no `agent`.

Passing `--sessions` avoids it for `measure batch`, but `work batch merged` prints its batch summary with no such option. `sessions_dir` is not changed by this batch, and I read this in the code without running it. A fix would read both directories.

### f5 Minor observation: the start-up runs past the driver's dispatch when the workflow ran before the graph
- item: i1474
- where: shopfloor/plugin/scripts/measure_batch_startup.py:56
With a run log, `dispatched` is replaced by the first node run's start, even when a `<batch> driver` dispatch came earlier. For a batch first driven by such a dispatch and then taken on by the graph, the starting session's requests between the two count as start-up. Taking the earlier of the two times would avoid it. No line of the batch names this case.
