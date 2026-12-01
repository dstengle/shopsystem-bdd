"""spec_composition (b606): spec/index.md's Composition written in the index form from the capability files."""
import tempfile
import unittest
from pathlib import Path

import spec_composition
from upgrades import module_field

LIVE = "---\nid: x\n%sretired: []\n---\n\n# X\n\n## Behaviour\n\n### [g1] G\n- [r1] A line.\n"
DEAD = "---\nid: x\nretired: [g1, r1]\n---\n\n# X\n\n## Behaviour\n\n## Moved\n\n| r1 | other#r1 |\n"
OLD = ("---\nid: c\n---\n\n# C\n\n## Composition\n\nThe capabilities, by module.\n\n### spec (core)\n\n"
       "| capability | narrator | group |\n|---|---|---|\n| `beta` | p | service |\n| `gone` | p | service |\n\n"
       "### Retired in 0.38.0\n\nEvery line moved: `alpha`.\n\n## Testing\n\nThe suite.\n")


class Composition(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        (self.root / "spec" / "capabilities").mkdir(parents=True)

    def capability(self, name, text):
        (self.root / "spec" / "capabilities" / ("%s.md" % name)).write_text(text)

    def index(self, text):
        (self.root / "spec" / "index.md").write_text(text)

    def read(self):
        return (self.root / "spec" / "index.md").read_text()

    def test_old_tables_written_in_the_index_form(self):
        self.capability("alpha", LIVE % "module: spec\n")
        self.capability("beta", LIVE % "module: spec\n")
        self.capability("gone", DEAD)
        self.capability("solo", LIVE % "")
        (self.root / "spec" / "modules").mkdir()
        (self.root / "spec" / "modules" / "solo.md").write_text("---\nkind: module\n---\n")
        self.index(OLD)
        self.assertEqual(spec_composition.write(self.root), ["spec/index.md"])
        self.assertEqual(self.read(), "---\nid: c\n---\n\n# C\n\n## Composition\n\nThe capabilities, by module.\n\n"
                         "| module | kind | capabilities |\n|---|---|---|\n| spec | core | beta, alpha |\n"
                         "| solo | module | solo |\n\n## Testing\n\nThe suite.\n")
        self.assertEqual(spec_composition.write(self.root), [])

    def test_section_made_when_missing(self):
        self.capability("alpha", LIVE % "module: alpha\n")
        self.index("---\nid: c\n---\n\n# C\n")
        spec_composition.write(self.root)
        self.assertEqual(self.read(), "---\nid: c\n---\n\n# C\n\n## Composition\n\n"
                         "| module | kind | capabilities |\n|---|---|---|\n| alpha | module | alpha |\n")

    def test_a_capability_in_no_module_in_no_row(self):
        """b907: a capability with no `module:` and no model file of its name is named in no row."""
        self.capability("alpha", LIVE % "module: spec\n")
        self.capability("loose", LIVE % "")
        self.index("# C\n")
        spec_composition.write(self.root)
        self.assertIn("| spec | module | alpha |", self.read())
        self.assertNotIn("loose", self.read())

    def test_a_capability_not_yet_upgraded_read_in_the_module_its_old_field_names(self):
        self.capability("alpha", LIVE % ("%s: spec\n" % module_field.OLD))
        self.index("# C\n")
        spec_composition.write(self.root)
        self.assertIn("| spec | module | alpha |", self.read())

    def test_kind_of_the_model_file(self):
        self.capability("alpha", LIVE % "module: stock\n")
        (self.root / "spec" / "modules").mkdir()
        (self.root / "spec" / "modules" / "stock.md").write_text("---\nkind: port\n---\n")
        self.index("# C\n\n## Composition\n\n| module | kind | capabilities |\n|---|---|---|\n| stock | core | alpha |\n")
        spec_composition.write(self.root)
        self.assertIn("| stock | port | alpha |", self.read())

    def test_no_requirement_anywhere_no_section(self):
        self.capability("gone", DEAD)
        self.index("# C\n")
        self.assertEqual(spec_composition.write(self.root), [])


if __name__ == "__main__":
    unittest.main()
