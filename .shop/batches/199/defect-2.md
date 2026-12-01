---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-199/d2
kind: defect
batch: batch-199
item: b930
date: 2026-12-01
---

# batch-199 d2

spec check says 'shop migrate upgrade brings a repository of an older release to its form' beside a missing kind: or a wrong id in a repository recorded at 0.47.0 or later too, where no upgrade step is pending and the upgrade changes nothing: merge a branch forked at 0.46.1 that adds a design-decision with no kind: into a repository upgraded to 0.48.0, run spec check, then migrate upgrade.
