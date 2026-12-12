---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-362/review-1
kind: review
batch: batch-362
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/383
head: 5f60713b0b59ad54eaa368d99c2ec485a2c90776
range: 7c4a6d830de3b73126a7d049474c62ec513dddc8..5f60713b0b59ad54eaa368d99c2ec485a2c90776
result: clean
---

# batch-362 review 1

## Verdict

The batch builds its four items: r29 and the three chores do what they ask, and I found no wrong answer against a line. There is nothing to fix before the merge; five observations follow.

## Findings

### f1 Important observation: nothing checks that claude takes the redefined reviewer over the plugin's own
- item: i1469
- where: shopfloor/plugin/scripts/langgraph_lookups.py:145
Risk: `pr-reviewer` declares no Bash, so the new grants work only if `--agents` with a `pr-reviewer` definition wins over the plugin's agent of the same short name, loaded with `--plugin-dir` and chosen with `--agent pr-reviewer`. If the plugin's agent wins, the reviewer has no Bash, while its prompt still names grep, sed -n and head as lookups it has.

What I verified by reading: the new tests check only the words `defined` returns. The Claude CLI's contract (`contract.toml` and `contract.feature`) has no requirement or scenario for `--agents`, and `test_claude_cli_contract.py` never passes it. The item's notes ask to check that the program's reviewer can really run the lookups, and nothing in the change shows that check. Decision 0187 has the provider's contract describe what the adapter uses.

Fix: add a requirement to the Claude CLI's contract, with a provider scenario that prompts a plugin agent declaring no Bash, redefined with `--agents`, to run a granted `head` call and shows the call is not denied.

### f2 Minor observation: the poll and route table leaves out an item of several tasks whose scenario breaks
- item: i1473
- where: shopfloor/tests/scripts/test_batch_route_next.py:133
By r344 the driver repairs every task of the item whose scenario broke. The poll's `pick` returns `fix task` with one task (`[broken]`, r161). The row "an item's scenario broke" gives each item one task, so the routers agree there and the difference never shows. The item's notes left this difference for the builder to judge against the lines. The test's docstring says a state where the routers differ with no line saying why is a defect to report, and neither the test nor the commits given here mention this one.

Reproduction, from reading: give the row `State("done done done", items=("b1", "b2", "b2"), failed=BROKE, broke=("b2",), submits=1)`. The route should ask for two repairs and the poll for one. Fix: record it as a defect item, or add a row naming the lines if it is on purpose.

### f3 Minor observation: an evaluation refused for an unknown node leaves a plan that refuses its corrected file
- item: i1460
- where: shopfloor/evals/run.py:200
`evaluate` calls `planned`, which writes `plan.json`, before `prepare.arm` checks that each node set is an agent's node of the program. With `[baseline.nodes."batches.submit"]` the run is refused, but its plan is kept. Once the file is corrected, the next run finds that folder, sees `arms` changed and refuses with "was begun with another arms: --new begins another", though no attempt ever ran. Fix: write the plan after both arms are made.

### f4 Minor observation: an arm whose nodes is no table crashes in place of a refusal
- item: i1460
- where: shopfloor/evals/run.py:65
`evaluation` takes `held[arm].setdefault("nodes", {})` and calls `nodes.items()` without checking that it is a table. With `nodes = 3` under `[baseline]` this raises an AttributeError with a traceback and no `outcome:` line, where every other form error is refused naming the key. Fix: add the arm to `wrong` when `nodes` is not a dict, before reading its items.

### f5 Minor observation: the change is over the size limit
- item: i1460
- where: -
The range changes 42 files, +2836 -57, against a limit of 1000 changed lines. i1460 makes most of it: the new modules in `evals/` and the tests in `tests/evals/` are about 1,800 lines. i1471 and i1473 make most of the rest.
