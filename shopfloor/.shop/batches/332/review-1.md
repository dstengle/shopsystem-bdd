---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-332/review-1
kind: review
batch: batch-332
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/353
head: 0212f6e0bb8bcf76d07845d56f14527c0cb858fe
range: a74d14f641d241ceb78ad31422d3fdf437c5795b..0212f6e0bb8bcf76d07845d56f14527c0cb858fe
result: fix-now
---

# batch-332 review 1

## Verdict

The batch adds i1385's test but does not fully build it. Four of i1358's seven paths run to their exit. The other three are strict xfails that name defects in the compiled program, and no backlog item carries those defects. One commit also touches a file outside the item's Chore files.

## Findings

### f1 Important fix now: a commit of i1385 touches tests/scripts/test_shop_run.py, outside the item's Chore files
- item: i1385
- where: tests/scripts/test_shop_run.py:161
The line `Chore files (a commit of the task touches no other path)` lists test_batches_run_paths.py, batches_run_paths_testing.py, fixtures, pytest.ini and code-map.md. Commit bd09ec78b also adds an entry to `MEANT` in tests/scripts/test_shop_run.py. That entry exempts `batches_run_paths_testing.py::process` from `test_every_shop_program_is_run_by_the_runner`, which checks that every run of a shop program goes through `shop_run.run`. The exemption exists only because `World.process` passes the program's `work batch route` argv to a raw `subprocess.run` (batches_run_paths_testing.py:163).

Two things are wrong. The commit breaks the item's file bound. And it adds an exception to a repository-wide check in order to make the new helper pass.

Fix: in `World.process`, run the route through `shop_run.run` with the program's words and the kwargs the program passes (cwd, timeout), returning a `CompletedProcess`. Then drop the `MEANT` entry, so the commit stays inside the Chore files.

### f2 Important observation: three of the seven paths do not reach their exit; they are strict xfails, and the defects they name are in no backlog item
- item: i1385
- where: tests/scripts/test_batches_run_paths.py:334
The item says each of i1358's seven paths ends at its exit with one submit a round. Three paths are `xfail(strict=True)`:
- `test_two_review_rounds_with_fix_now_findings_then_a_clean_one` (UNFOUND): `langgraph_runtime.spelled` writes `--review finding`, and `work batch route` refuses it with `finding not named`.
- `test_an_item_parked_on_its_implementer_s_question` and `test_every_item_parked_abandons_the_batch` (UNASKED): the agent's whole reply is passed as `--reply` and read as plain text, so the open question's reason is lost.

The chore check passes because these are xfails, but the fix-now loop, park and abandon have not been shown to work end to end. CLAUDE.md requires a stated intention to go into the backlog in the same turn. I searched `.shop/backlog` for `langgraph_runtime`, `--review finding` and the reply-parsing defect. Only i1384 (renames), i1389 (withdrawn into i1385) and i1265 mention `langgraph_runtime`, and none of them is a fix for either defect.

The fixes are in plugin/scripts/, outside this chore's files, so they cannot go on this branch. Each defect should be filed with `shop work idea`, naming the xfail it will turn to a pass, before merge.

### f3 Minor observation: the helper calls a private function of batch_findings
- item: i1385
- where: tests/scripts/batches_run_paths_testing.py:264
The scripted reviewer builds its reply with `batch_findings._finding_text`. If that private function is renamed or reshaped, the helper breaks silently and the reason is not obvious. A public renderer, or writing the finding text inline, would avoid this.

### f4 Minor observation: amend and merge leave temporary folders behind
- item: i1385
- where: tests/scripts/batches_run_paths_testing.py:287
`amend` and `merge` each make a folder with `tempfile.mkdtemp` outside pytest's `tmp_path`. `git worktree remove --force` deletes only the `tree` child, so every run leaves an empty `amend-*` or `merge-*` folder in the system temp folder. Rooting these under `self.root.parent` (the test's tmp_path) would fix it.
