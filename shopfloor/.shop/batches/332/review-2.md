---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-332/review-2
kind: review
batch: batch-332
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/353
head: d0d78434fa729974d10d010be707da74f2988528
range: 0212f6e0bb8bcf76d07845d56f14527c0cb858fe..d0d78434fa729974d10d010be707da74f2988528
result: clean
---

# batch-332 review 2

## Verdict

The fix resolves f1. `World.process` now sends the real `work batch route` through `shop_run.run`, and the `MEANT` exemption for `batches_run_paths_testing.py::process` is gone. The range's net change is a three-line edit to the helper plus the removal of that one `MEANT` line. Every check in `## Runs` passes, as it does at the base.

## Findings

None.

## Earlier findings
- f1: fixed. Commit 24dba6ad2 splits the program's argv into the interpreter, the program and its arguments, and calls `shop_run.run(program, *args, python=python, ...)`. It passes on the program's own options (cwd, timeout) and drops `text` and `capture_output`, which `shop_run.run` already sets. Commit 8eab303b8 moves `compiled()`'s run of `shop spec compile` to `shop_run.run` as well. Commit 16bf4fb1d removes the `MEANT` entry that an earlier merge had left on the batch branch. The risk I checked: `shop_run.run` returns a `Ran`, which rewrites `returncode` to match the outcome and strips the outcome line from stderr, while a raw `subprocess.run` keeps both as they were. I read `langgraph_nodes.py:33-45` to see what the compiled graph uses: it parses the JSON envelope on stdout and reads stderr only when stdout is not JSON. It never reads `returncode`, and `Ran` leaves stdout unchanged under `--json`. So the graph's routing is unchanged. `tools check` (ruff, vulture) passes, so the edit leaves no unused import.
