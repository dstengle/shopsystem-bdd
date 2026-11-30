---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-188/d2
kind: defect
batch: batch-188
item: b920
date: 2026-11-30
---

# batch-188 d2

tests/scripts/test_migrate_upgrade_domain.py::test_notes_cli_is_scaffolded_and_its_lines_named asserts 'area: notes-cli' after an upgrade to the plugin's own version, so it fails as soon as plugin.json says 0.46.0 and the upgrade runs the step modules. Reproduce: set plugin.json's version to 0.46.0 and run that test alone.
