---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-445/review-2
kind: review
batch: batch-445
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/477
head: e96a80aceeaa61af3e1d5656cb66f90a9b6d2f7d
range: 1f48dc5803d8ebb92bc8b2415169bfe833171f23..e96a80aceeaa61af3e1d5656cb66f90a9b6d2f7d
result: clean
---

# batch-445 review 2

## Verdict

The fix takes out the `job-thread/<name>` refusal that no line asked for, so `work link request` now writes the thread as given, the same way `work request --thread` does. The docstring and `commands.md` no longer describe the refusal. A new test checks that a plain name is written to `part_of`. No test or scenario relied on the old refusal, and every run passes. One hardening observation, nothing to fix now.

## Findings

### f4 Minor observation: an empty --thread is written as an empty part_of
- item: i1662
- where: shopfloor/plugin/scripts/request_moves.py:204
Once the refusal is gone, `link_thread` strips the thread and writes it whatever it is. So `shop work link request q<n> --thread ""` (or `--thread "  "`) writes `part_of: ` with nothing after it. argparse's `required=True` checks only that the flag is present, not that it has a value. `work request --thread ""` behaves the same way at `request_moves.py:161`, so the two commands still agree, and no line asks for a refusal here. If a line ever does, both commands should refuse a blank thread together. The `--help` text in `backlog_reports.py:95` still suggests `job-thread/<name>` as the form; that is a hint and refuses nothing.

## Earlier findings
- f1: fixed
