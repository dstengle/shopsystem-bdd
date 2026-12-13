---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-392/review-1
kind: review
batch: batch-392
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/413
head: d6b3d21f0a4a6dde6545f38abacc99e65d22d402
range: 13e49a5806824d18b39607b18c6629dd102f3cd3..d6b3d21f0a4a6dde6545f38abacc99e65d22d402
result: clean
---

# batch-392 review 1

## Verdict

The batch builds both items: every line r18 to r25 is met in code and by a test that checks what is linked and what is not, and i1551's changes stay in its chore files and keep the Linux assertions. The size (821 of 1000 lines) and the runs are clean. There is nothing to fix before the merge; two observations.

## Findings

### f1 Minor observation: three install tests are skipped on any machine without dpkg-deb, Linux included
- item: i1551
- where: tests/scripts/test_tools_grammar.py:60
The skip is on the absence of `dpkg-deb`, not on macOS. On a Linux machine without it, the download, second install and no-dpkg-deb tests used to fail and now pass over in silence, so a run there looks green with GF's unpacking untested by this file. The item allows a skip of what needs `dpkg-deb` itself, and Ubuntu's runner has the program, so nothing is lost today. `gf_package` in tests/scenarios/analysis_tools_world.py (read to check this) already writes a Debian package in plain Python. Building the package that way would let the three tests run everywhere with no skip.

### f2 Minor observation: the Purpose of the pages capability does not speak of the front page
- item: i1555
- where: -
In spec/capabilities/pages.md the Purpose still says only "An artifact of the shop opened by its name as a readable page that links every artifact it names", while the capability now also holds the page of the whole shop, opened with no name (r18 to r25). That Purpose is what the capability's own page shows first, so a newcomer reading it is not told of the front page. No line asks for the change; one sentence added to the Purpose would settle it.
