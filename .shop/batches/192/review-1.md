---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-192/review-1
kind: review
batch: batch-192
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/214
head: afdbd3f4236bb813a90bd7129335e0dd69f1c4cf
range: 7107ca030e216ff032323907fa0665ed17b4bcb2..afdbd3f4236bb813a90bd7129335e0dd69f1c4cf
result: fix-now
---

# batch-192 review 1

## Verdict

The batch builds code-analysis#r18 and both chores' stated work. One finding to fix: `features bindings`, a check of the review brief, now says `refused` when it ran and found something. The other four findings are observations.

## Findings

### f1 Important fix now: features bindings that finds something says refused, which the brief reads as could not run
- item: b943
- where: scripts/features:242
`main` calls `respond("features", ..., args)` with no `checks=`, and `bindings` has no `--check` option. So `_read` (scripts/adapter_cli_respond.py:157-163) takes the exit 1 of `cmd_bindings` (scripts/features_bindings.py:145 and 152: a lost or unbound scenario) as `refused`, and its exit 0 as `returned`. The brief's own run shows the second: `features bindings --unbound` says `outcome: returned`.

The requirements and the model say otherwise. feature-reading#r12 and #r14 say the service "shall fail the check", and spec/model/analysis.md:115 gives `vet` the outcomes `passed | failed → each unbound scenario or binding`.

The envelope misread this before the batch. The batch now says the word on stderr and makes readers rely on it. `features bindings --unbound` is one of the default `[review] checks` (scripts/batch_brief.py:43, and .shop/delivery.toml). An unbound scenario is therefore briefed as `Outcome: refused (base: returned)`. The new text of agents/pr-reviewer.md tells the reviewer that a refused check "could not run", and, when it was refused at the base too, to write an observation naming what was not checked. This also makes the documented gate `grep -qx "outcome: passed"` fail on a clean `bindings` run. It goes against decision 0156: a check that could not run is told apart from one that found something.

Fix: in scripts/features pass `checks=args.command == "bindings"` to `respond`, as scripts/tools does for `check` and `size`, so it says `passed` or `failed`. Its `Refused` raises stay refused. Add a case for each outcome to `ANSWERS` in tests/scripts/test_said_outcome.py. `scripts/features` and `tests/` are both in b943's files.

### f2 Minor observation: tools size says failed when it could not run
- item: b942
- where: scripts/tools_size.py:13
When `git ls-files` fails, `tracked` writes git's error and calls `sys.exit(1)`. `_handled` now turns that into exit 1, and `size` is in `checks`, so the outcome is `failed`, as for a file over the limit. Read, not run: `shop tools size` outside a git repository takes this path. It is the other check of scripts/tools in the default review checks. `raise Refused(done.stderr.strip())`, as scripts/tools_check.py does for its git failure, would tell the two apart. b942's notes do not list this module.

### f3 Minor observation: the logic check refuses a broken import of the plugin's own as a missing grammar tool
- item: b942
- where: scripts/model_report.py:162
`cmd_logic` turns every ImportError whose name is not `spec_solve` into a refusal naming `grammar tool:<err.name>`. A failed import inside the plugin (`cannot import name X from spec_findings`) is an ImportError too, so it is refused with "run shop tools install" in place of `broken` with its traceback. An ImportError with no name reads "no None". Read in the code and in the imports of scripts/spec_solve.py (lines 33-40), not run. Limiting it to the names of the external tools (clingo, pgf) would close it.

### f4 Minor observation: the refusal without clingo names nothing in its envelope, and no test holds the interpreter it names
- item: b942
- where: scripts/model_check.py:95
`needing_clingo` writes three lines on stderr and returns 2. Under `--json`, `_read` makes each line an error of its own with empty `names`, so one refusal is three errors. The grammar tools' refusal gives one error naming `grammar tool:gf`. b942's notes retire checking#r28 and leave this refusal to its unit test, but tests/scripts/test_could_not_run.py asserts only `refused` and "clingo", and only with `SHOPSYSTEM_MODEL_REEXEC` set. The path that lists the interpreters tried is run by `test_check_without_clingo_exits_2` in tests/scripts/test_model_output.py, which asserts only a non-zero outcome and "clingo". The retired scenario's check that this interpreter is named is gone. Raising `Refused` with a name, and asserting `sys.executable` in the message, would restore it.

### f5 Minor observation: the change is over the size limit
- item: -
- where: -
132 files, +1594 -534, against a limit of 1000 changed lines. Most of it is b944 (the tests moved to tests/shop_run.py, with that module and tests/scripts/test_shop_run.py) and b943 (outcome_read, its readers, tests/scripts/test_outcome_read.py and tests/scripts/test_said_outcome.py).
