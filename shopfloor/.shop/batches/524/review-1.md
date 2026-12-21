---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-524/review-1
kind: review
batch: batch-524
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/567
head: 25a27c7a0eefd5e05b254c4528f2ca1e47030ae7
range: 872b9d33a3875bc2047d96c91730c7b9d8288029..25a27c7a0eefd5e05b254c4528f2ca1e47030ae7
result: fix-now
---

# batch-524 review 1

## Verdict

The batch builds i1780 as its notes ask. i1781 is built but for one fault: the page and feature checks it adds to the brief run the driving checkout's scripts on the batch's tree, so a batch that changes a generator is judged by the old one. One finding to fix.

## Findings

### f1 Important fix now: the added checks of generated files run the main checkout's scripts, not the batch tree's
- item: i1781
- where: shopfloor/plugin/scripts/batch_brief_change.py:40
`kinds` writes the page's check, and the features' check, with `batch_git.SCRIPTS`. That is `plugin_home.SCRIPTS`, the absolute folder of the scripts running `shop work batch brief`. In this repository that is the main checkout's `plugin/scripts`, while the check runs with the batch's worktree as its folder. `shopfloor/.shop/delivery.toml` says why this is wrong here: "a batch's review checks run the batch tree's own scripts (paths relative to the tree each check runs in), not the main checkout's (b173)".

Risk verified by reading, not by a run:
- `shop spec show work --check` compares the tree's page with the text its own `spec_work_structure.py` builds, including the `HEAD` and `WORK` constants of that file.
- A batch that changes that generator and renews the page correctly is therefore compared with the old generator's text. The brief says `failed` at the head and `passed` at the base, which the reviewer must report as a finding.
- The other way round, a batch that changes the generator and forgets to renew the page can pass.
- Since the page's text is no longer in `change.diff`, this check is all the reviewer has for it.
- `batch_command.kept` does not mend it: it moves relative paths only, and `checks` here does not call it.

In this repository the features check is covered by `[review] checks`, so the page is the case that bites. A context that keeps its own plugin and does not list the features check has the same fault there.

Fix: when the context folder's layout keeps the plugin (`plugin_home.plugin_folder(tree)` is not None), name the script by its path in the tree, as `plugin/scripts/shop`. Keep the absolute `SCRIPTS` only for a context that holds no plugin. `test_each_changed_kind_of_generated_file_has_its_check_once` pins the absolute path in a shop that keeps its plugin in `plugin/`, so it needs to expect the tree's own path, with a case for a context that holds no plugin.

### f2 Minor drop: `_near` takes an argument it does not use
- item: i1781
- where: shopfloor/plugin/scripts/batch_brief_change.py:62
`_near(text, first, last)` never reads `first`, and `_line` works it out for each run. The start of the line is kept because the head of every unchanged run is kept. Removing the parameter changes nothing.
