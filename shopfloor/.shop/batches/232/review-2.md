---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-232/review-2
kind: review
batch: batch-232
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/254
head: 95329266096c7b2ac3c7ae0b7a47d3d17ddae8f6
range: c1fa1c2d2336b233684ffc4a076963ed4050636e..95329266096c7b2ac3c7ae0b7a47d3d17ddae8f6
result: clean
---

# batch-232 review 2

## Verdict

Both earlier findings are fixed. The fix commits change nothing beyond what the findings asked for, and every check in `## Runs` passes at `Head:`. One new observation.

## Findings

### f6 Minor observation: three rewritten lines in upgrading.md are now longer than the page's usual wrap
- item: b1089
- where: plugin/docs/upgrading.md:408
The page is wrapped at about 120 columns. Commit 5a223ea8b rewrote three sentences without re-wrapping them, so lines 408, 524 and 604 now run past that width (line 604 ends "...`--import base`); a word of your own spelled as one of its kinds then needs `Redefines: base.` on its entry"). No check enforces the wrap, since `tools check` passed, and the rendered page reads the same. This is only how the source looks. Fix, if wanted: re-wrap those three lines.

## Earlier findings
- f1: fixed
- f2: fixed
