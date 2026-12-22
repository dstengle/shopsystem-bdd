---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-555/review-2
kind: review
batch: batch-555
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/608
head: 330a894f55595a41b8b13f5e54499620f9125c43
range: e88904346d63d537de837e1c4b079b87d3ec3261..330a894f55595a41b8b13f5e54499620f9125c43
result: clean
---

# batch-555 review 2

## Verdict

The fix for f1 is right. The page's data now gives every item the provenance worked out, whatever word its file keeps, and the header reads that value. Two cosmetic findings, neither of which holds the merge.

## Findings

### f4 Minor drop: a space is missing in the contract's list of required fields
- item: i1890
- where: shopfloor/spec/adapters/pages.toml:133
The fix's edit left `"fields","origins"` without the space that every other entry of the list has. The TOML reads the same. Fix, if the line is touched again: put the space back.

### f5 Minor drop: the code map's row does not name the new provenance value
- item: i1890
- where: -
The row of `scripts/spec_page_artifact_data.py` in `docs/reference/code-map.md` (line 154) lists what the data holds: name, kind, title, status, fields, origins, connections, text and mentions. The data now also has `provenance` at its top level, which the row leaves out. The module's docstring and `spec/adapters/pages.toml` both state it, and the module's concern is unchanged. Fix, if the row is touched again: add who raised an item.

## Earlier findings
- f1: fixed
