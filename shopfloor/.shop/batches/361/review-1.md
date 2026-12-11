---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-361/review-1
kind: review
batch: batch-361
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/382
head: 8d736fbbe3bde599192173bc5a0ee84db55bb17b
range: 7c9c2ff7430eb7b198416f97e27f51fb6406aea2..8d736fbbe3bde599192173bc5a0ee84db55bb17b
result: fix-now
---

# batch-361 review 1

## Verdict

The batch builds b202, and i1461's line r28 holds for the short-option calls its scenario and tests use. One thing must be fixed first: the sed guard as written to the PATH crashes on every long option except `--expression`.

## Findings

### f1 Important fix now: the written sed guard crashes with a NameError on any long option but --expression
- item: i1461
- where: plugin/scripts/langgraph_lookups.py:132
`GUARD` embeds only the source of `sed_script_writes` and `sed_writes`. `sed_writes` also reads the module global `QUIET`:
```
            elif name not in QUIET and name != "line-length":
```
The guard script never defines `QUIET`. So in the guard on the agent's PATH, every long option other than `--expression` raises `NameError`. Python prints a traceback and exits 1, and sed never runs. Examples: `sed -n --regexp-extended '/a|b/p' f`, `sed -n --posix 1p f`, `sed -n --line-length=5 l f`.

That breaks a read-only lookup that decision 0199 grants, and that the module's docstring and the code-map row say the guard passes to sed. A writing call such as `--in-place` is refused only by this crash, not by the guard's "denied" message. The tests miss it for two reasons:
- `test_a_call_that_reads_is_not` calls `ll.sed_writes` inside the module, where `QUIET` exists.
- `test_the_guard_denies_a_writing_call_and_runs_a_reading_one` runs the real guard only with short options.

Fix: write `QUIET = %r` into `GUARD`, or move the tuple inside `sed_writes`. Add a guard-level case to the test: a reading call with a long option (for example `-n --posix 2p`) that runs, and `--in-place` denied with the "denied" message.

### f2 Minor observation: the guard on PATH is proved only against the stand-in claude, not the real Bash tool
- item: i1461
- where: tests/scenarios/graph_runner_world.py:57
The scenario's stand-in `claude` makes the call with `subprocess.run(shell=True)` in the environment it inherits. That shows `agent_env(grants)` puts the guard first on the PATH. It does not show that Claude Code's Bash tool, which may rebuild PATH from a shell snapshot, resolves `sed` to the guard. The guard also cannot see shell-level writes such as `sed -n 1p a > out`, whether the allow rule lets them through depends on Claude Code's permission check. I verified neither, because I cannot run anything. i1419's virtual environment relies on the same PATH mechanism.

### f3 Minor observation: feature_file_tools_handlers.unoverstated and the `generated` context key are left dead
- item: b202
- where: tests/scenarios/feature_file_tools_handlers.py:252
Commit dad7bccc0 deleted the branch rather than moving it. That is sound: `C2.GENERATED` holds only `declining`, and only `feature_file_tools_capability.py` uses it, through its own `w["entailed"]`. Two things now have no reader:
- `unoverstated()`
- the line in design_model_check_handlers_conditions.py:79-80 that sets `step.context["generated"]`

Both lie outside the chore's files, so they need an item to remove them.

### f4 Minor observation: the SENSES guard bound was raised from 460 to 480
- item: i1461
- where: tests/scripts/test_grammar4_guards.py:58
The bound is loosened to make room for the `effect` attribute that the item's model gives tool call, which comes to 464 senses. This follows the docstring's practice and gives a reason, but it is still a raised ceiling. If the model had named the call's attribute with a word not already in use, it would not have been needed.
