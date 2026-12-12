"""spec_solve_cover (items r137, r138, i1522): an If line covers a line it takes precedence over when its state holds in
every state of that line. Each case is two lines of the domain-model fixture's notes on one trigger, r10 the line of
another form and r11 the If line; a cover is said only when r10's own words entail r11's."""
import shutil

import pytest
import spec_solve
import spec_solve_cover
import spec_solve_precedence
from plumbing import layout, plugin_home

FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
KEEP, REFUSE = "the notes service shall keep the note.", "then the notes service shall refuse the request."
ARCHIVED, IF_ARCHIVED = "when the person archives the note, " + KEEP, "if the person archives the note, " + REFUSE
EITHER = "While the status of a note is one of `active` or `retired`, "
PAIR = [("notebook#r10", ["notebook#r11"])]


def covered(root, kept, refused):
    """What `covering` gives of the two lines, the only precedence pair over r10 that `spec logic` names."""
    lay = layout.located(root)
    shutil.copytree(FIXTURE.spec, lay.spec)
    path = lay.capability("notebook")
    path.write_text("%s\n### [g10] A note kept\n- [r10] %s\n\n### [g11] A note not kept\n- [r11] %s\n" % (
        path.read_text(), kept, refused))
    over = [(w, [i for i in by if i == "notebook#r11"])
            for w, by in spec_solve_precedence.of(spec_solve.run(root, entail=False)) if w == "notebook#r10"]
    assert over == PAIR, spec_solve.unread(root)
    return spec_solve_cover.covering(root, over)


@pytest.mark.parametrize("kept, refused", [
    # drafting r107 over r106 (batch-161 review 1 f1): the state of the one is what the trigger of the other says
    ("When the person labels a note with a tag that the note carries, " + KEEP,
     "While a note carries a tag, if the person labels the note with the tag, " + REFUSE),
    ("While a note is `active`, " + ARCHIVED, "If the person archives a note, " + REFUSE),
    ("While a note is `active`, " + ARCHIVED, "While a note is not `draft`, " + IF_ARCHIVED),
    ("While a note is `active`, " + ARCHIVED, EITHER + IF_ARCHIVED),
    (EITHER + ARCHIVED, "While a note is not `draft`, " + IF_ARCHIVED),
    ("While a note carries no tag, " + ARCHIVED, "While a note carries no tag, " + IF_ARCHIVED),
    # the values a closed list leaves (batch-380 review 1 f1)
    ("While a note is not `draft`, " + ARCHIVED, EITHER + IF_ARCHIVED),
], ids=["trigger", "stateless", "another-value", "one-of", "each-of", "no", "values-left"])
def test_an_if_line_that_holds_in_every_state_covers(tmp_path, kept, refused):
    assert covered(tmp_path, kept, refused) == PAIR


@pytest.mark.parametrize("kept, refused", [
    ("When the person archives a note, " + KEEP, "While a note is `active`, " + IF_ARCHIVED),
    (EITHER + ARCHIVED, "While a note is `active`, " + IF_ARCHIVED),
    ("While a note is not `draft`, " + ARCHIVED, "While a note is `active`, " + IF_ARCHIVED),
    ("While a note carries a tag, " + ARCHIVED, "While a note carries no tag, " + IF_ARCHIVED),
    ("While a note is `active`, " + ARCHIVED, "While a note is `active`, if the person archives another note, " + REFUSE),
    ("While no note whose priority is `high` carries a tag, when the person archives a note, " + KEEP,
     "While no note carries a tag, if the person archives a note, " + REFUSE),
    ("While a note carries a tag, " + ARCHIVED, "While a note carries at least two tags, " + IF_ARCHIVED),
    ("While a note is not `draft`, " + ARCHIVED,
     "While the status of a note is one of `draft` or `active`, " + IF_ARCHIVED),
    # a note with no priority is one whose priority is not `low`
    ("While the priority of a note is not `low`, " + ARCHIVED, "While the priority of a note is `high`, " + IF_ARCHIVED),
], ids=["stateless", "one-of", "another-value", "no", "another-thing", "no-of-two", "count", "some-values-left",
        "no-value"])
def test_an_if_line_that_holds_in_some_states_does_not_cover(tmp_path, kept, refused):
    assert covered(tmp_path, kept, refused) == []


def test_no_pair_is_read_of_nothing(tmp_path):
    assert spec_solve_cover.covering(tmp_path, []) == []
