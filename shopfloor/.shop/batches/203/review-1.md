---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-203/review-1
kind: review
batch: batch-203
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/224
head: a932d123c889f3b69d202149fd215d09708f3283
range: 703536b1c6fc665c0d020e792072333ead94d3d5..a932d123c889f3b69d202149fd215d09708f3283
result: fix-now
---

# batch-203 review 1

## Verdict

The batch builds r63 and its five chores. One finding to fix: b980's new test fails the repository's `check` run, which passed at the base. The two existing assertions changed in `tests/scripts/test_model_forms.py` and the `exits_ok` one in `tests/scenarios/migration_tools_handlers_thens.py` are the ones the notes of b962, b972 and b971 name. The change is within the size limit.

## Findings

### f1 Important fix now: the new delivery settings test fails tools check (vulture)
- item: b980
- where: tests/scripts/test_delivery_settings.py:14
`python3 scripts/tools check --base 703536b1c` passed at the base and fails at the head, on two lines of its output:

```
tests/scripts/test_delivery_settings.py:14: unused variable 'message' (100% confidence)
tests/scripts/test_delivery_settings.py:14: unused variable 'rels' (100% confidence)
```

The stub of `shop_files.committed` names parameters its lambda never reads, so merging it leaves the repository's own check failing. Ruff and import-linter pass; these two names are the only cause. Fix: take the arguments without naming the unread ones. `set_setting` passes all four positionally, the write last, so this does the same:

```python
monkeypatch.setattr(delivery_settings.shop_files, "committed", lambda *given: given[-1]())
```

### f2 Minor observation: the refusal of a price of inf says it is not a number of 0 or more
- item: b980
- where: scripts/delivery_settings.py:43
`PRICE`'s text is still "numbers of 0 or more", and `value` prints it in the refusal. Read: `work settings set prices.x '{ input = inf, output = 1.0, cache_read = 1.0 }'` is now refused as "is not a table of ..., numbers of 0 or more", though inf is at least 0, so the message does not say what is wrong. "finite numbers of 0 or more" would.

### f3 Minor observation: the pasted forms output is still said to be after 0.47.0, verbatim
- item: b962
- where: docs/reference/capability-file.md:387
The paragraph was rewritten and the output pasted again with the `kind:` column, but it still says "This is its output after 0.47.0, verbatim". The plugin released as 0.47.0 prints no kinds; the column comes with the unreleased change. The release named should be the next one.

### f4 Minor observation: the changelog says more than migrate run writes
- item: b971
- where: CHANGELOG.md:49
The bold sentence says `shop migrate run` writes the `kind:` of "each file it leaves in `spec/`". `kinded` (`scripts/upgrades/migrate_spec.py:92`) covers only `spec/index.md`, `spec/decisions/` and `spec/capabilities/`: a `spec/universal.md` or a vocabulary file with no kind gets none. The list after the colon is right, and r63 asks for no more; only the bold sentence overstates it.
