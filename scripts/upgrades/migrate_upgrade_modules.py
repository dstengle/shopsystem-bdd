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

from upgrades import migrate_upgrade_scratch as scratch
from upgrades.migrate_upgrade_ids import Changes

NAME = "modules"


def plan(root):
    root = Path(root)
    changes = Changes()
    changes.notes = []
    spec = root / "spec"
    for path in sorted((spec / "model").glob("*.md")):
        changes.texts["spec/model/%s" % path.name] = scratch.model(path.read_text())
    with scratch.laid(root) as copy:
        for path in sorted((spec / "vocabulary").glob("*.md")) + sorted((spec / "capabilities").glob("*.md")):
            rel = path.relative_to(root).as_posix()
            changes.texts[rel] = (copy / rel).read_text()
        index = copy / "spec" / "index.md"
        if index.is_file():
            changes.texts["spec/index.md"] = spec_composition.composed(copy, index.read_text())
    toml = root / ".shop" / "modules.toml"
    if toml.is_file():
        changes.texts[".shop/modules.toml"] = re.sub(r"(?m)^modules(\s*=)", r"files\1", toml.read_text())
    for rel in list(changes.texts):
        if (root / rel).read_text() == changes.texts[rel]:
            del changes.texts[rel]
    return changes
