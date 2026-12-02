---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-214/review-1
kind: review
batch: batch-214
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/235
head: f5ca245713f0a7497231519b2cac7bdf80fea538
range: f0c0c06a95affe3b65ce3651e5403c83130fcf51..f5ca245713f0a7497231519b2cac7bdf80fea538
result: clean
---

# batch-214 review 1

## Verdict

The batch builds all three lines of b1021 (shop#r14, r15 and r16). `work context paths` reads the spec folder from the layout file, gives the default layout when the folder holds no layout file, and refuses a layout file out of its form naming it. `plugin_home` and the entry points that now resolve through `layout` are the item's own work, as its Notes describe. No test was removed or weakened, `features generate --check` passed, every new file has its code-map row, and no file is over 300 lines. The change is 649 lines against a limit of 1000. No finding holds the merge; there are two observations.

## Findings

### f1 Minor observation: a relative `--context-folder` is read against the context folder, not the current directory
- item: b1021
- where: scripts/shop_contexts.py:87
The `--root` of `work` now defaults to `layout.root_option()`, the context folder written relative to the current directory. `paths` then joins `--context-folder` onto that root: `(Path(root) / folder).resolve()`. The reference text says the command locates "the one `--context-folder` names". But a person in a subfolder of a context passes a path relative to where they stand, and the command reads it from somewhere else.

Reproduction:
1. Take a context `/c` that holds `spec/index.md`.
2. In `/c/sub`, run `shop work context paths --context-folder inner`.
3. It locates `/c/inner`, not `/c/sub/inner`.

The scenarios always run from the repository's top, so they do not catch this. Fix: resolve `--context-folder` against `Path.cwd()` and keep `root` only for the default case.

### f2 Minor observation: the context folder search walks past the git repository it starts in
- item: b1021
- where: scripts/plumbing/layout.py:491
`layout.found` walks every parent up to `/`. `migrate_write.context_root` bounds what it finds by the git top level (scripts/plumbing/migrate_write.py:27), but `root_option()`, which `work`, `spec` and `features` use, and `context_folder()`, which `measure` and the conversation and request hooks use, do not.

Reproduction:
1. Take a git repository that holds no `spec/index.md` or `context.toml` yet, for example a fresh repository before `migrate init`, or a product shop with no spec.
2. Put it inside a folder that is a context.
3. Run `shop work list` in it. It acts on the outer context, and the hooks keep quotes in the outer context's record.

Before this change, `--root` defaulted to `.`. Fix: stop the walk at the repository's top level, as `context_root` does.
