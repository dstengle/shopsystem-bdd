---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-555/review-1
kind: review
batch: batch-555
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/608
head: e88904346d63d537de837e1c4b079b87d3ec3261
range: 19f71f2e0886e2c5af0b08f4c158f5d162095d25..e88904346d63d537de837e1c4b079b87d3ec3261
result: fix-now
---

# batch-555 review 1

## Verdict

The batch builds r124 to r129, and most of i1890's notes. One finding to fix: the item's page leaves out who raised the item wherever its file still keeps `own` or `peer`, which is nearly every item of this shop. Two observations.

## Findings

### f1 Important fix now: who raised an item is not shown where its file still keeps `own` or `peer`
- item: i1890
- where: shopfloor/plugin/scripts/spec_page_artifact_data.py:38
i1890's notes ask that the item's page show who raised the item beside its status, "by the provenance spec_page_work_data.provenance works out". Decision 0236 puts "for an item who raised it" in the header. The code works the provenance out only when the item's file has no `provenance` field:

```python
if artifact.kind == "item" and "provenance" not in every:
```

Otherwise the file's raw word goes to the front end, and `raisedBy` in web/src/words.ts returns null for any word outside its list, `own` and `peer` among them. The page then says nothing.

What I read in this shop's backlog: 1876 item files keep `provenance: own` or `peer`, and only 3 have no provenance field. 23 of the 1876 also have an `origin` or a `derives_from`. i1883 is one, with `provenance: own` and `origin: quote-473`. `worked_out` (backlog_provenance.py) follows the origin first and gives `human` for it, which `shop work show` prints, while its page shows no raiser. For `own` without an origin it gives `not-known`, and for `peer` it gives `other-bounded-context`; the page shows neither.

The tests hold the gap in place: the `i33` case of ArtifactParts.test.tsx asserts that `own` shows nothing.

Fix: give the front end the worked-out provenance for every item, whatever its file keeps. Either always set the `provenance` value from `provenance(shop, artifact.name)`, or, if the field is to stay as the file has it (pages line on returning every artifact field), give the worked-out one beside it and have `raisedBy` read that. Add a test of an item that keeps `own` and has a quote as its origin, and change the `i33` case.

### f2 Minor observation: with --json an answer can still pass the answer limit
- item: i1865
- where: shopfloor/plugin/scripts/spec_page_show.py:33
Read in the code, not run. The text is cut so that the plain part and its notice fit in 30,000 characters. With `--json` the same part is put in the response's envelope and its newlines and quotes are escaped, so a nearly full part of many lines prints more than 30,000 characters. An item, a request, a quote or a directive shown with `--json` and no `--part` skips the parts altogether (`return view(args)`), so a long one is printed whole with no notice. commands.md documents that second case, and r124 to r127 are met in the plain form, but an agent reading the JSON can still be cut silently, which is what the item set out to end. A fix would size the part by its JSON form when `--json` is given.

### f3 Minor observation: what is kept of which files are Python files only grows
- item: i1890
- where: shopfloor/plugin/scripts/spec_code_files.py:79
Read in the code, not run. The kept `python` data has one entry for each pair of git's blob and path of every tracked file that does not end in `.py`, the shop's Markdown files among them. A changed file adds a new entry and the old one is never taken out, so the file read at each start grows with every commit that changes such a file. The `mentions` data does not have this: it is written from the present texts alone. A fix would write only the entries of the files git lists now.
