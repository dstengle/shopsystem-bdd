"""model_foreign (b1132): a measurement record of a trial on one of the plugin's examples (docs/examples/), its id and
its about that example's context's, is that context's data: spec check reads no node of it, names it in a notice and
finds no problem in it. A measurement of a context no example holds is still a file problem and unresolved."""

import unittest

from plumbing import layout
from test_model import HAVE_CLINGO, ModelTest

EXAMPLE = "example.org/notes/notes-cli"         # the notes example's context (docs/examples/notes-cli/spec/index.md)
RECORD = str(layout.default().records / "measurements" / "2026-01-01-trial.md")     # relative to the fixture's root


def measurement(path, name="2026-01-01-trial"):
    return (f"---\nid: measurement/{path}/{name}\nkind: measurement\nabout: bounded-context/{path}\n"
            "date: 2026-01-01\n---\n\n# A trial\n")


@unittest.skipUnless(HAVE_CLINGO, "clingo is needed to solve")
class ForeignMeasurementTest(ModelTest):

    def test_a_measurement_of_an_example_s_context_is_named_in_a_notice_and_checked_no_further(self):
        self.good()
        self.write(RECORD, measurement(EXAMPLE))
        found, r = self.check_json()
        self.assertEqual((found["unresolved"], found["problems"]), ([], []), found)
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual(len([n for n in found["notices"] if n.startswith(RECORD + ":") and EXAMPLE in n]), 1, found)
        text = self.run_model("check")
        self.assertIn(f"notice: {RECORD}:", text.stdout)
        self.assertEqual(text.returncode, 0, text.stdout)

    def test_a_measurement_of_a_context_no_example_holds_is_still_a_problem(self):
        self.good()
        self.write(RECORD, measurement("other.org/x/y"))
        found, r = self.check_json()
        self.assertEqual(len([p for p in found["problems"] if p.startswith(RECORD + ":")]), 1, found)
        self.assertEqual(len([d for d in found["unresolved"] if d.startswith(RECORD + ":")]), 1, found)
        self.assertEqual(found["notices"], [], found)
        self.assertEqual(r.returncode, 1)

    def test_a_measurement_whose_about_names_another_context_than_its_id_is_still_a_problem(self):
        self.good()
        self.write(RECORD, measurement(EXAMPLE).replace(f"about: bounded-context/{EXAMPLE}",
                                                        "about: bounded-context/other.org/x/y"))
        found, _ = self.check_json()
        self.assertEqual(found["notices"], [], found)
        self.assertEqual(len([p for p in found["problems"] if p.startswith(RECORD + ":")]), 1, found)


if __name__ == "__main__":
    unittest.main()
