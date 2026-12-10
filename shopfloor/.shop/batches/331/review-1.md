---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-331/review-1
kind: review
batch: batch-331
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/352
head: 905fe74a445452dfd7ae3f6b05737d7cb15aad33
range: 12d7c9ebab39943907bcdf3bc61cfa670ce7c2d1..905fe74a445452dfd7ae3f6b05737d7cb15aad33
result: clean
---

# batch-331 review 1

## Verdict

The batch builds both items. i1384 deletes `spec_program_flow.py`, takes the read bindings out of the code, the adapter spec, the provider contract and the commands docs, and renames the `spec_program*` files to `langgraph_*`. It retires r8-r13, marks adapter decisions 0001, 0004 and 0006 superseded by new decisions 0008-0010, and marks 0007 retired. i1388's templates match batch.js's texts (the test checks the fixed words) and are embedded in the compiled source. All runs pass, as they did at the base. The deleted read-binding tests are what i1384 asks for. The one test whose operation changed (to `measurement.conduct`) still checks the generic prompt, and the new template tests cover repair. Nothing to fix now; the observations below do not hold the merge.

## Findings

### f1 Minor observation: the change is over the size limit
- item: i1384
- where: -
`## Size` gives 40 files, +568 -443: 1011 changed lines against a limit of 1000. i1384's renames, its deleted `spec_program_flow.py` and its adapter spec and decisions make up most of it.

### f2 Minor observation: a repair after a refused finish is not told where the batch brief is
- item: i1388
- where: plugin/scripts/langgraph_prompts.py:150
batch.js's `repair` always ends its instruction with `The batch brief is ${step['batch brief'] || `.shop/worktrees/${B}-driver/brief.md under ${ROOT}`}.` The Python template leaves the sentence out when the request holds no `batch brief`. The finish-refused repair request that `batch_route_build.py:182` returns holds no batch brief, so in a run that sentence is never said. Separately, `{times}` (batch.js's "(N times in a row ...; a third parks the item)") and `{about}` (the finding's title and where in `fix`) are always empty, because the next requests do not hold them. So for these operations the run's prompts still differ from the workflow's, which is what the item wanted to remove. Fix: fall back to the driver brief path as batch.js does.

### f3 Minor observation: a directive written over several lines reaches the agent cut to its first line
- item: i1388
- where: plugin/scripts/langgraph_nodes.py:132
`directive.hook_text` prints a directive's later lines indented (`d.words.replace("\n", "\n  ")`). `directives()` keeps only lines starting with `- directive-`, so the continuation lines are dropped. I checked that `work directives --hook --json` does put the hook text in `content` as a string (`adapter_cli_respond.respond`), so the read itself works. Reproduction: a live directive whose words have a newline; the prompt's RULES carry only its first line.

### f4 Minor observation: a review brief found in the previous reply takes precedence over the build request's batch brief
- item: i1388
- where: plugin/scripts/langgraph_prompts.py:145
`prompt()` passes `briefed(because)` for every templated operation, and `prompt_of` sets `brief` to `brief or request["batch brief"]`. If the reply before an `implementers.build` ever ends in a line naming an existing file, the build is pointed at that file instead of the request's batch brief. For `batches.resume`'s reply today the last line is a worktree directory, so `isfile` is false and nothing goes wrong. Fix: pass the brief only for `reviews.review`.

### f5 Minor observation: the renamed langgraph files are now in no module's file group
- item: i1384
- where: .shop/modules.toml:9
Before, the `specification` module's pattern `scripts/spec_*.py` matched `spec_program*.py`. `langgraph_target.py`, `langgraph_source.py`, `langgraph_runtime.py`, `langgraph_nodes.py` and `langgraph_prompts.py` match no table now, so `spec coupling` no longer counts their imports. `modules.toml` was not among the item's chore files. Either add a pattern for them, or record in an item that they are the adapter's and belong to no module.

### f6 Minor observation: i1388's own check no longer runs at Head, and i1388 has no changelog entry
- item: i1388
- where: plugin/CHANGELOG.md:67
i1388's check runs `tests/scripts/test_spec_program_prompt.py` and `test_spec_program_runtime.py`, which i1384 renamed, so it cannot be run again on the merged branch. The tests themselves live on as `test_langgraph_prompt.py` and `test_langgraph_runtime.py` and are in i1384's check. The changelog has i1384's entry but none for i1388's templated prompts.
