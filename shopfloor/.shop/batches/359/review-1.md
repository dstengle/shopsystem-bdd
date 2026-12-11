---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-359/review-1
kind: review
batch: batch-359
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/380
head: ce8dd2966863d9d1d5bcca9403d9bbb0c963de87
range: d74f06896a245feca374431c0067d0dd2289407f..ce8dd2966863d9d1d5bcca9403d9bbb0c963de87
result: fix-now
---

# batch-359 review 1

## Verdict

The batch builds b290 and most of i1450. One finding to fix: for some `features` subcommands, `shop --root <folder>` passes the folder on, but it is silently ignored and the command works on the current directory's context.

## Findings

### f1 Important fix now: shop passes --root to features subcommands that ignore it, so they work on the current directory's context
- item: i1450
- where: plugin/scripts/shop:47
The rule is r24: "When the person runs a plugin tool with a context folder, the shop service shall locate the context folder and complete the request." `passed_on` turns `shop --root c1 features <sub> ...` into `features --root c1 <sub> ...` for every features subcommand except `test`. Only `generate` and `vocab` act on that folder.

The risk was that the top-level `--root` of `features` does not reach every subcommand. I checked `plugin/scripts/features:226-265`. The top-level option is stored as `root_before`, and only `generate` and `vocab` copy it into `args.root` (line 261-262, `if hasattr(args, "root")`). The other subcommands never read it:
- `count`, `list`, `deprecated` and `bindings` run `load(args.dir)`, where `--dir` defaults to `features`, relative to the current directory.
- `bindings` also reads `--tests`, which defaults to `tests`, relative to the current directory.

Reproduction: from a folder that holds another context, `shop --root c1 features bindings --unbound` reports that context's bindings, not c1's. It still says it completed, so the person gets a wrong answer with no refusal.

The shop docstring (line 4-6) and the code-map row both say `features` takes the folder this way, which hides the problem. `tools` has a smaller case of the same thing: its `--root` is read only by `check` and `size`, so `map`, `tests-of`, `untested` and `refs` run from the current directory.

The fix is to treat every subcommand that takes no `--root` like measure and migrate: have `moved` return true for them, so shop changes into the folder before it runs them. That means features `count`, `list`, `deprecated` and `bindings`, and tools `map`, `tests-of`, `untested`, `refs`, `probe` and `install`. Also add a scenario or unit case for `shop --root c1 features bindings`.

### f2 Minor observation: shop_handlers_run registers a ThenExitsOk local that no step of its scenario uses
- item: i1450
- where: tests/scenarios/shop_handlers_run.py:278
The r24 scenario has no "exits" Then. `W.local("ThenExitsOk")(completed)` is guarded by `ours`, so it does no harm, but it is a handler that no line or step asks for. Remove it, or say in the docstring which step it serves.
