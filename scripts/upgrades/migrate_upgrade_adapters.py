"""The 0.48.0 upgrade steps "adapter specs" (b963, upgrades r58-r60): each tracked adapter spec `adapters/<name>/spec/`,
told by its index file's `kind: adapter`, brought to the file forms the top `spec/` was brought to by an earlier step,
by that step's own plan over `adapters/<name>/` as the root, its paths under that folder. The steps are rows of their
own in migrate_upgrade's STEPS (`STEPS`), so that each is planned from the tree the one before left. Nothing of a
provider's contracts (`provider/`) or the adapter decisions (`adr/`) is written or named. A repository with no adapter
spec is left alone."""
import re
from pathlib import Path

import model_forms
from plumbing import layout
from plumbing.frontmatter import frontmatter
from plumbing.migrate_layout import tracked

from upgrades import (
    migrate_upgrade_kinds,
    migrate_upgrade_modules,
    migrate_upgrade_modules_folder,
)
from upgrades.migrate_upgrade_ids import Changes

INDEX = re.compile(r"(adapters/[^/]+/)spec/index\.md")
KEPT = ("provider/", "adr/")     # never edited, so never a file for a session to reword


def folders(root):
    """The folder `adapters/<name>/` of each tracked adapter spec of `root`."""
    found = [m.group(1) for m in map(INDEX.fullmatch, sorted(tracked(root))) if m]
    return [folder for folder in found
            if frontmatter(layout.located(root / folder).index.read_text())[0].get("kind") == model_forms.ADAPTER]


class Step:
    """The upgrade step `step` over each adapter spec in place of the repository."""

    def __init__(self, step):
        self.step = step

    def plan(self, root):
        root = Path(root)
        changes = Changes()
        changes.notes = []
        for folder in folders(root):
            found = self.step.plan(root / folder)
            changes.moves += [(folder + old, folder + new) for old, new in found.moves]
            changes.texts.update((folder + rel, text) for rel, text in found.texts.items())
            changes.failures += [folder + failure for failure in found.failures]
            changes.notes += self._notes(folder, found.notes)
        return changes

    def _notes(self, folder, notes):
        """The step's notes `<name>: <path> ...`, each path under the adapter spec's folder."""
        head = self.step.NAME + ": "
        rests = [note.removeprefix(head) for note in notes]
        return [head + folder + rest for rest in rests if not rest.startswith(KEPT)]


STEPS = [("0.48.0", "adapter specs: " + step.NAME, what + " of each adapter spec adapters/<name>/spec/", Step(step))
         for step, what in (
             (migrate_upgrade_modules, "name each part of the domain model a module in its files"),
             (migrate_upgrade_kinds, "write the kind: of each design-decision, capability and vocabulary file that says none"),
             (migrate_upgrade_modules_folder, "move each file of the old modules folder to the modules folder"),
         )]
