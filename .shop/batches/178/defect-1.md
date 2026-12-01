---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-178/d1
kind: defect
batch: batch-178
item: b874
date: 2026-12-01
---

# batch-178 d1

work batch review run again (a resubmit after a fix round) drops a task's own edits to the paths the rebuild writes (spec/, features/, the spec corpus, the catalogues): batch_rebuild.rebuild writes them again from the base, and batch_merge.merge returns early ('merged before: nothing to merge') for a task branch with no new commit, so _kept never runs for it. The published head loses the edits with no refusal. Seen in batch-202: 518896bf0 set b677's table in spec/adapters/cli.toml back to the default. Reproduce: in tests/scripts/test_batch_merge.py's _rebuilt fixture, merge theirs, commit the rebuilt spec/cap.md again with its first body, merge theirs again with the same since: the corrected body is gone.
