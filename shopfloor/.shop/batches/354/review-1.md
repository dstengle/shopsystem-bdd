---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-354/review-1
kind: review
batch: batch-354
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/375
head: babc1c95433e5628e1abbfe7b24453ddb6c319f5
range: 970033f8ce02fbb1342f7e59ae4e6a289c8f09b3..babc1c95433e5628e1abbfe7b24453ddb6c319f5
result: clean
---

# batch-354 review 1

## Verdict

The batch builds all three items, and no finding holds the merge. Scenarios r53 and batches r388 (i1437), the chore and its check (i1438), and parsing r56 (i1439) are built as their lines say. Every run in `## Runs` passed, at `Head:` and at the base, so the `.feature` changes come from `shop features generate`. The change is 28 files, +330 -64, well under the limit of 1000 changed lines. The new Python file `tests/scenarios/feature_file_tools_workspace.py` has its row in the code map. No test was removed or weakened. In `batches_handlers_venv.py`, the exact-list assertion became a regex that holds the same text with or without the article, and it keeps `len(step.nps) == 1`. One hardening observation follows.

## Findings

### f1 Minor observation: `shop features --root` before a subcommand other than generate or vocab is accepted and ignored
- item: i1437
- where: plugin/scripts/features:226
The new top-level option `--root` (`dest="root_before"`) is read only when the subcommand has its own `--root` (`if hasattr(args, "root")`, so only generate and vocab). `shop features --root <worktree> count --by-tag`, `list` or `bindings` parse without error, give no warning and run against the current folder (`load(args.dir)`), not the worktree named. No line asks for those subcommands to take `--root`, and no client sends this today. But someone who has learnt that `--root` goes before the subcommand gets the wrong context's answer with nothing to tell them. Reproduction: from the base checkout, run `shop features --root <a task worktree> count --by-tag`; it counts the base checkout's features. A possible hardening is to refuse `root_before` when the subcommand is not generate or vocab.
