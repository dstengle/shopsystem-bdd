---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-344/review-1
kind: review
batch: batch-344
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/365
head: db5a7df2e40bedf381e67b1df21d72a8d1106790
range: e48c3cf5c9e3421316eaf7862b398e480d839ba7..db5a7df2e40bedf381e67b1df21d72a8d1106790
result: clean
---

# batch-344 review 1

## Verdict

The batch builds all four items. reviews r31, r32 and r33 are built in `batch_rerun` (`collected`, and the r33 branch of `breaking_alone`), and their scenarios are bound. The look-at prompt, `shop tools --root` and `test_check_scale` each do what their chore asks. Every run passed at `Head:` and the change is under the size limit. I have no finding to fix now; there are two observations.

## Findings

### f1 Minor observation: no prompt tells the implementer about `--root`, though i1424 says i1422 would do it
- item: i1424
- where: plugin/scripts/langgraph_prompts.py:24
i1424's notes say "The prompt's PROMPT_TOOLS naming --root is left to i1422's chore of langgraph_prompts.py". i1422's chore does not ask for this, and its commit 010158b93 does not do it. `PROMPT_TOOLS` still says only "no cd (give absolute paths, and git -C <folder>)" and never mentions `shop tools ... --root <worktree>`. An implementer under the graph's grants can now run the brief's checks as written, but no prompt tells it that `--root` exists. Neither item's chore line asks for this text, so it does not hold the merge. Fix: an idea that adds `--root` to `PROMPT_TOOLS`.

### f2 Minor observation: `shop tools size` run from a subfolder now covers the whole context folder
- item: i1424
- where: plugin/scripts/tools_size.py:37
`--root` defaults to `layout.root_option()`, the context folder at or above the current directory. `cmd_size` now always does `os.chdir` there before `git ls-files`. Before this change, a run from `shopfloor/plugin/` listed only that folder's tracked files, relative to it. Now it lists every tracked Python file of `shopfloor/`, with paths relative to `shopfloor/`. The contract text describes the new behaviour and no client runs size from a subfolder today (the brief's checks run in the context folder), so this is a behaviour change to note, not a fault. Reproduction: in `shopfloor/plugin`, run `python3 scripts/tools size --limit 200` before and after the change. The `--root` option is also accepted and silently ignored after `probe`, `map` and `refs` (the shared `given` parent at plugin/scripts/tools:404).
