"""registry_file: a registry that is not of its form is not checked, and says what is wrong."""
import pytest
from channels_world import CHANNEL, World
from rules_world import PACK, Rules, run_rules

HELD = '[[packs]]\nname = "%s"\nrules = ["image-named"]\n' % PACK
REMARKED = '[[rules]]\nid = "one-way-back"\nholds = "Each page has one way back."\nquote = "quote-1"\n'


@pytest.fixture
def rules(tmp_path):
    return Rules(World(tmp_path))


def checked(rules, text):
    rules.world.write("channels", CHANNEL, rules.world.channel_text())
    rules.world.write("rules", CHANNEL, text)
    rules.world.run = run_rules(rules.world.root, rules.checker)
    return rules.world.run


@pytest.mark.parametrize("text, why", [
    ("packs = ", "Invalid value"),
    ("", "the registry holds no standing rule"),
    ('title = "Rules"\n', "the registry has no key title"),
    ("[[packs]]\n", "a rule pack has no name"),
    ('[[packs]]\nname = "%s"\n' % PACK, "the rules of the rule pack `%s` are not a list of ids" % PACK),
    ('[[packs]]\nname = "%s"\nrules = [1]\n' % PACK, "are not a list of ids"),
    (HELD + HELD, "the rule pack `%s` is said twice" % PACK),
    (HELD.replace('"image-named"', '"image-named", "image-named"'), "the standing rule `image-named` is said twice"),
    (HELD + REMARKED.replace("one-way-back", "image-named"), "the standing rule `image-named` is said twice"),
    (REMARKED.replace("quote = ", "said = "), "the standing rule `one-way-back` has no key said"),
    ('[[rules]]\nid = "one-way-back"\nholds = "One."\n', "the standing rule `one-way-back` has no quote"),
    ('waivers = ["image-named"]\n' + HELD, "each waiver is a table"),
    (HELD + '[[waivers]]\nrule = "image-named"\nreason = "So."\n', "a waiver has no page"),
])
def test_a_registry_of_another_form_is_not_checked(rules, text, why):
    done = checked(rules, text)
    assert (done.returncode, done.stdout) == (2, "")
    assert "the registry of the channel `%s` is not of the registry form" % CHANNEL in done.stderr and why in done.stderr
    assert rules.checker.asked == []


def test_a_rule_pack_the_checker_does_not_run_is_refused(rules):
    done = checked(rules, HELD.replace(PACK, "another-pack"))
    assert done.returncode == 2 and "the rule pack `another-pack` is not `%s`" % PACK in done.stderr


def test_a_rule_from_a_remark_is_said_not_to_be_run(rules):
    done = checked(rules, HELD + REMARKED)
    assert done.returncode == 0 and rules.checker.asked[0][1] == ("image-named",)
    assert rules.lines("not run: ") == ["the standing rule `one-way-back`, from the remark `quote-1`: Each page has one "
                                        "way back."]
