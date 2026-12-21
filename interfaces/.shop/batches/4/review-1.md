---
id: review/missingmass.io/shopsystem/interfaces/batch-4/review-1
kind: review
batch: batch-4
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/578
head: 45201cba56bb82ec62db7e640575f3f9ec4004fc
range: 6c4fc5bd65d9e81d9873e2802f187e4dd3225f81..45201cba56bb82ec62db7e640575f3f9ec4004fc
result: clean
---

# batch-4 review 1

## Verdict

The batch builds all nine requirement lines of i3 and the three runs passed. Nothing holds the merge; there are four minor observations.

## Findings

### f1 Minor observation: what is inside an iframe is not checked, and nothing says so
- item: i3
- where: interfaces/scripts/axe_checker.py:26
The risk was that a page with a frame passes without its frame being checked. I read `axe_playwright_python/sync_playwright.py`: `Axe.run` evaluates the axe script and `axe.run` in the page's main frame only, so an iframe's document never gets axe-core. The rule that would report this is `frame-tested`, which axe-core tags `review-item`, and `rules/web.toml` leaves it out by name as "a rule of its own running". A page with a faulty iframe would therefore pass with no fault and no uncertain finding. `_where` is written for targets inside frames, which this way of running does not reach. The work page is the only page the channel names today, and I did not run a page with a frame. Fix: evaluate the script in each frame of the page before the run, or hold `frame-tested` in the registry so an unchecked frame is listed as uncertain.

### f2 Minor observation: a registry with a rule from a remark is said to hold when that rule was not run
- item: i3
- where: interfaces/scripts/rules_command.py:27
With no fault, the first line says the standing rules of the channel "hold on each of its pages" and the exit is 0, even when the registry holds a `[[rules]]` entry that nothing checks. A later `not run: ` line corrects it, and `test_a_rule_from_a_remark_is_said_not_to_be_run` pins this behaviour. A registry of remark rules alone passes with no rule run at all. No requirement line asks for the `not run: ` output; the item's notes put the check of such a rule in a later item. `rules/web.toml` holds no such rule today. Fix: have the first line say that only the rules that were run hold, and give the unrun rule a requirement line in the later item.

### f3 Minor observation: a channel with no page passes even where there is no accessibility checker
- item: i3
- where: interfaces/scripts/rules_command.py:81
The checker is only found missing when it is asked about a page. `channel_file.read` accepts a channel file with no `[[pages]]`, so `_found` makes no call, and the command prints that the rules hold on each page and exits 0. Line r23 says the request is refused while no accessibility checker exists, whatever pages the channel has. The one channel kept has a page, so nobody meets this today. Fix: refuse a channel with no page, or ask the port whether the checker exists before going through the pages.

### f4 Minor observation: the change is over the size limit
- item: i3
- where: -
The brief gives 24 files, +1099 -71, against a limit of 1000 changed lines. The batch has one item, i3, which makes all of it. About half is tests: `rules_steps.py`, `rules_world.py` and the four new files under `tests/scripts/`. The generated feature adds 102 lines. No Python file I counted is over 300 lines.
