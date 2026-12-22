---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-549/review-1
kind: review
batch: batch-549
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/601
head: 55cb287464f1e4d89771bf66ab6c40fafe4a041c
range: deb000b39c0ac352cf6276899a1b736972426c95..55cb287464f1e4d89771bf66ab6c40fafe4a041c
result: fix-now
---

# batch-549 review 1

## Verdict

The batch builds the lines of both items, with one defect to fix: `shop spec read adapter-contract --table` crashes on a name written in brackets, and on any adapter contract that holds an array of tables. This is from reading the code; I ran nothing.

## Findings

### f1 Important fix now: reading a contract table crashes on `[[...]]` where it must return or refuse
- item: i1866
- where: shopfloor/plugin/scripts/spec_reading.py:134
`table_path` unpacks exactly one key at each level: `[(key, data)] = (data[0] if isinstance(data, list) else data).items()`. For a line that opens an array of tables, `tomllib.loads("[[x]]")` gives `{"x": [{}]}`. After the first key, `data` is `[{}]`, which is truthy, so the loop goes round again and unpacks the items of an empty dict. That raises `ValueError`, which nothing in `spec_reading` catches.

It is reached in two ways:

- The name asked for. `table` calls `table_path("[%s]" % name)`, so a name written as the file writes it becomes an array-of-tables header:

```
shop spec read adapter-contract cli --table "[programs]"
shop spec read adapter-contract cli --table "[nothing]"
```

  specification-reading r18 asks for a refusal naming a table the contract does not hold; the command crashes instead.

- The contract's own text. `opens` calls `table_path` on every line, so one `[[...]]` header anywhere in an adapter contract makes every `--table` read of that contract crash, against r16. The contracts under `spec/adapters/` hold no such header today, but it is valid TOML, and the code means to handle it: both `table_path` and `opens` have a branch for lists.

Commit ff6a0da70d brought this in. The loop it replaced, `for key, data in data.items()`, ended quietly on the empty dict.

Fix: take the first element of a list before testing whether anything is left, so that an empty dict ends the loop. Add cases to `tests/scripts/test_spec_reading.py` for a contract holding a `[[...]]` table, read by that table's name and by another's, and for a bracketed name.

### f2 Minor observation: the new script test of the links step has no code-map row
- item: i1863
- where: -
`CLAUDE.md` says the code map holds each Python file of `shopfloor/tests/` with its concern, and that a new concern gets a new file and a row there. The change adds `tests/scripts/test_migrate_upgrade_links.py`, and `docs/reference/code-map.md` gets no row for it, while the batch's other new Python files each get one. I searched the map: no `test_migrate_*` file has a row, so the gap is older than this batch, and `test_the_code_map_is_whole` does not require rows for tests. Fix: add a row beside that of `tests/scripts/test_spec_reading.py`.

### f3 Minor observation: the change is over the size limit
- item: i1866
- where: -
The brief gives 24 files, +2260 -5, against a limit of 2250 changed lines: 15 over. i1866 makes most of it, with its two modules, its handlers, its script test, its capability file and its generated feature and corpus page. Generated files account for 842 of the added lines over both items.
