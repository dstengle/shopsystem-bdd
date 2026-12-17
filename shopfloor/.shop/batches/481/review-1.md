---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-481/review-1
kind: review
batch: batch-481
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/524
head: 4227ea43ff97b2fd5655e1884c69adee1e295249
range: 73e116b7e1a7835d54aca0049e81771f20776ee6..4227ea43ff97b2fd5655e1884c69adee1e295249
result: clean
---

# batch-481 review 1

## Verdict

The batch builds i1717's three lines. `shop spec mark slice` without `--mode` now marks the slice `involved` and runs it (r166). `shop spec pursue` without `--mode` sets the job and each open slice to `involved` (r164), and with `--mode delegated` sets them to `delegated` (r165). Before running the slices that wait for no earlier slice, the goal run sets these modes in one commit. `shop features generate` replaced the retired r151 and r153 scenarios with the r164 to r166 scenarios. No test was weakened, and every run passed as it did at the base. The only finding is one observation about a slice run that is reached with no mode kept.

## Findings

### f1 Minor observation: a slice run with no mode kept is still designed delegated
- item: i1717
- where: plugin/scripts/product_run.py:3
The docstring of `product_run` and its code (line 100, `entry.get("mode", DELEGATED) == DELEGATED`, outside the change) still treat a slice that has no kept mode as `delegated`. Its entry use case is then designed by the slice designer instead of being put to the person. Both paths i1717 changes now always keep a mode. `cmd_mark` passes `DEFAULT_MODE`, which is `involved`, and `pursue` sets the mode of every open slice. So no line of the batch is broken. But a slice marked before this release, or a slice run reached by any other route, would still skip the person, and that goes against decision 0220's default. What I verified: `product_mark_cli.cmd_mark` line 24 always gives a mode when marking, so only slices with no kept mode take this path. Hardening: make the default inside `product_run` `involved` too, under a line that says so.
