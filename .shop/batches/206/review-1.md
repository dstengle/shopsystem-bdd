---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-206/review-1
kind: review
batch: batch-206
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/227
head: 9063ba6a1bae4bcecbfb3f65214f04cdbc280e76
range: 6322ca0dd977aef69b41ddd470317f19301e430e..9063ba6a1bae4bcecbfb3f65214f04cdbc280e76
result: clean
---

# batch-206 review 1

## Verdict

The batch builds both items: shop#r8 to shop#r12 each have the behaviour, scenario and binding their line asks for, and b864's chore stays within its files. Nothing to fix before the merge; five observations.

## Findings

### f1 Minor observation: the remedy for a plugin version file with no version is refused as written
- item: b866
- where: scripts/shop_inspect.py:53
Risk named: the message says to write the release in the file, "then run `shop migrate upgrade`". Verified by reading `upgrade` in scripts/upgrades/migrate_upgrade.py:195: it refuses any tree with an uncommitted change (`uncommitted`, scripts/plumbing/migrate_write.py:26). The file just edited by hand is such a change. Following the message literally ends in "could not start from a tree with an uncommitted change: .shop/plugin-version". The line only asks that the file be named, so this is not a wrong answer against shop#r10. Fix: say to commit the file before the upgrade.

### f2 Minor observation: the message for a file holding no version does not read as a sentence
- item: b866
- where: scripts/shop_inspect.py:53
`refusal(held)` is reused inside another sentence, and is worded for "Tell the person that ...". By reading, an empty file gives:

```
failed: the plugin version file .shop/plugin-version holds no version, and that it is empty: write the plugin's release ...
```

Fix: compose the message from `VERSION_FILE` and `held` in place of `refusal`.

### f3 Minor observation: a context configuration that is not UTF-8 crashes the inspection
- item: b866
- where: scripts/shop_inspect.py:24
Risk named: docs/reference/commands.md says the check names the context configuration when it "cannot be read". `shop_contexts.kept` (scripts/shop_contexts.py:41) reads the file as UTF-8 and catches only `tomllib.TOMLDecodeError`, and `contexts` catches only `Refused`. By reading, a `.shop/contexts.toml` holding the byte `0xff` raises `UnicodeDecodeError`, so the command answers `broken` and names no part. `no_version` reads `.shop/plugin-version` with no guard, with the same result. No client writes such a file today, and `kept` is older than this batch. Fix: turn `UnicodeDecodeError` into a finding naming the part.

### f4 Minor observation: tests/scripts/test_shop_inspect.py has no row in the code map
- item: b866
- where: docs/reference/code-map.md:330
CLAUDE.md says the code map holds each Python file of `scripts/` and `tests/` with its concern. The map gains rows for `scripts/shop_inspect.py` and `tests/scenarios/shop_handlers_inspect.py` and none for the new test module. Its neighbour `tests/scripts/test_shop_contexts.py` has no row either, so the gap is older than this batch.

### f5 Minor observation: the change is over the size limit
- item: b864
- where: -
The brief gives 24 files, +830 -218, which is 1048 changed lines against a limit of 1000. Most of it is b864: the rewrite of docs/talking-with-claude.md and the commands moved to docs/internals-tour.md, text largely moved rather than new. The rest is b866: its module, scenarios, corpus and tests.
