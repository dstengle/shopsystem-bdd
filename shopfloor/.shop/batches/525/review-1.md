---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-525/review-1
kind: review
batch: batch-525
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/568
head: 837b697359a668736520b7bb9b47dbf68239ac59
range: c443ecf67dc4ee66c51560307828ec4837aa3235..837b697359a668736520b7bb9b47dbf68239ac59
result: fix-now
---

# batch-525 review 1

## Verdict

The batch builds the lines of both items; one finding to fix: `shop features test` crashes with a traceback where a refusal belongs.

## Findings

### f1 Important fix now: features test crashes on a layout or shop file out of its form instead of refusing
- item: i1791
- where: shopfloor/plugin/scripts/features_test.py:57
Before this change the command read no layout. Now `run` calls `kept(folder)` before pytest, and `kept` calls `layout.of`, which raises `Refused` for a `context.toml` that is not TOML, not UTF-8 or has an unknown entry, and for a shop file out of its form. `kept` handles only the `BARE` reason and raises every other one again.

Nothing above it turns that into a refusal. `features`' `main` returns `features_test.run(...)` directly, outside `respond`. `Refused` is a plain `Exception`, so `adapter_cli_respond.run` catches it in its `except Exception` branch: it prints a traceback, says `outcome: broken` and exits 1.

I verified this by reading `features` `main` (both paths to `features_test.run`), `adapter_cli_respond.run`, `shop_refused.Refused` and `layout._entries`; I ran nothing. It goes against decisions 0156 (exit 1 only for a crash) and 0178 (every refusal leaves by one path at the outcome refused).

Fix: answer a `Refused` from `kept` as the other commands do, with its message naming the file, `outcome: refused`, exit 0 and no traceback. Add a script test with a malformed `context.toml`.

### f2 Minor observation: a run that is stopped keeps no output, and an interactive pytest option prompts unseen
- item: i1791
- where: shopfloor/plugin/scripts/features_test.py:74
Pytest's output goes to a file in a temporary folder and is moved to `output.txt` only once pytest has ended. If the command is killed by a caller's time limit, it has printed nothing, `output.txt` is still the earlier run's or absent, and the temporary folder may stay behind in the scratch folder. Before, what pytest had printed so far was on the terminal. In the same way `--pdb`, passed through to pytest, writes its prompt to the file and waits on stdin with nothing shown. Read in `pytest_run`, not run. No line names either case. A possible hardening is to name the file being written on stderr at the start, or to keep the partial output when the run is interrupted.

### f3 Minor observation: a file can count as described by a row for another folder, and no test file is ever named as without a row
- item: i1783
- where: shopfloor/plugin/scripts/tools_code_map.py:41
`described` tries every tail of a path against every path or pattern in the file cells, so a row for `plugin/scripts` also describes a file under another `scripts` folder. For example, the tail `scripts/measure_batch_testing.py` of `tests/scripts/measure_batch_testing.py` matches the row `scripts/measure_*.py`.

In this repository that hides nothing today, because the map also has the folder rows `tests/scripts/` and `tests/scenarios/`, and the vocabulary lets a row be a folder of files. Those folder rows do mean that `code-map` never answers `<path>: no row` for a test file under them, though neither `measure_batch_testing.py` nor `model_fixture.py` has a row of its own. The new text in `agents/batch-implementer.md` tells an agent that a Python file with no row is named so, which it could take as proof that a test helper has its row. A possible hardening is to try a shorter tail only when no file at the longer path fits the row, and to say in the agent text that a folder row counts.
