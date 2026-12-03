---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-208/d1
kind: defect
batch: batch-208
item: b927
date: 2026-12-01
---

# batch-208 d1

The refusal of an old modules folder names shop migrate upgrade, and not whose folder it is. Reproduce: in the notes example recorded at 0.47.0, commit spec/model/notes-cli.md beside spec/modules/ (an older branch merged in), or record 0.46.0 with spec/model/ ignored by git and upgrade: spec check fails naming shop migrate upgrade, and migrate upgrade says no upgrade step is pending. A table of .shop/modules.toml with modules and no files is refused by spec coupling with the same dead end. spec check of adapters/<name>, whose parent alone holds spec/model/, names spec/model/ as if the adapter spec's own.
