"""The 0.46.0 upgrade step "modules" (b920, upgrades r49; decision 0153): each part of the domain model is named a
module in its files, and a file already in its form is kept as it is.
- each model file `spec/model/<x>.md`, vocabulary file and capability in a module is written in its form, as the
  scratch copy gives it (migrate_upgrade_scratch's `model`, `vocabulary` and `capability`); a capability in no module
  is left alone;
- `spec/index.md`'s `## Composition` is written in the index form over the files so written (spec_composition, read
  on the scratch copy: the header `| module | kind | capabilities |`, each kind its model file's);
- `.shop/modules.toml`'s key `modules = [...]` is renamed `files = [...]` (decision 0151's table)."""
import re
from pathlib import Path

import spec_composition
import spec_modules
from plumbing import layout

from upgrades import migrate_upgrade_scratch as scratch
from upgrades.migrate_upgrade_ids import Changes

NAME = "modules"


def plan(root):
    root = Path(root)
    changes = Changes()
    changes.notes = []
    lay = layout.located(root)
    for path in sorted((lay.spec / spec_modules.OLD_NAME).glob("*.md")):
        changes.texts[lay.relative(path)] = scratch.model(path.read_text())
    with scratch.laid(root) as copy:
        for path in sorted(lay.vocabulary.glob("*.md")) + sorted(lay.capabilities.glob("*.md")):
            rel = lay.relative(path)
            changes.texts[rel] = (copy / rel).read_text()
        index = layout.located(copy).index
        if index.is_file():
            changes.texts[lay.relative(lay.index)] = spec_composition.composed(copy, index.read_text())
    toml = lay.modules_table
    if toml.is_file():
        changes.texts[lay.relative(toml)] = re.sub(r"(?m)^modules(\s*=)", r"files\1", toml.read_text())
    for rel in list(changes.texts):
        if (root / rel).read_text() == changes.texts[rel]:
            del changes.texts[rel]
    return changes
