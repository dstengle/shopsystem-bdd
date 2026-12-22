"""The steps of features/channels.feature that are of a channel's standing rules alone, taken into test_channels.py: the
When runs `channels check rules` with a fake accessibility checker."""
import pytest
import rules_world
from accessibility import Finding
from channels_world import CHANNEL, PAGE
from pytest_bdd import given, parsers, then, when


@pytest.fixture
def rules(world):
    return rules_world.Rules(world)


@given(parsers.re(r"(?:an accessibility checker a\d+|a registry r\d+)"))
def a_checker_or_a_registry():
    """The one there is, unless the scenario says otherwise."""


@given(parsers.re(r"the accessibility checker a\d+ exists"))
def checker_exists(rules):
    assert rules.checker.exists


@given("no accessibility checker exists")
def no_checker(rules):
    rules.checker.exists = False


@given(parsers.re(r"the channel (?P<c>c\d+) exists"))
def channel_exists(world, c):
    assert world.channel == world.named[c] == CHANNEL


@given(parsers.re(r"the channel (?P<c>c\d+) has the page (?P<p>p\d+)"))
def channel_has_page(world, c, p):
    assert 'name = "%s"' % world.named[p] in world.channel_text()


@given(parsers.re(r"the channel c\d+ has no page"))
def channel_has_no_page(world):
    world.paged = False


@given(parsers.re(r"the page (?P<p>p\d+) has the address (?P<a>a\d+)"))
def page_has_address(world, p, a):
    assert 'address = "%s"' % world.named[a] in world.channel_text()


@given(parsers.re(r"no page of the channel c\d+ has an address whose reachability is `not reachable`"))
def each_page_answers(world):
    assert world.drawings.answers


@given(parsers.re(r"no page of the channel c\d+ has an address whose loading is `not loaded`"))
def each_page_loads(world):
    assert world.drawings.loads


@given(parsers.re(r"the channel c\d+ has the registry r\d+"))
def channel_has_registry(rules):
    assert rules.kept


@given(parsers.re(r"the channel c\d+ has no registry"))
def channel_has_no_registry(rules):
    rules.kept = False


@given(parsers.re(r"a finding (?P<f>f\d+)"))
def a_finding(world, f):
    world.named[f] = {"what": rules_world.WHAT}


@given(parsers.re(r"the certainty of the finding (?P<f>f\d+) is `(?P<certainty>definite|uncertain)`"))
def certainty_of_finding(world, f, certainty):
    world.named[f]["definite"] = certainty == "definite"


@given(parsers.re(r"the page p\d+ has the finding (?P<f>f\d+)"))
def page_has_finding(world, rules, f):
    rules.find(**world.named[f])


@given(parsers.re(r"a frame (?P<f>f\d+)"))
def a_frame(world, f):
    world.named[f] = rules_world.FRAME


@given(parsers.re(r"the frame (?P<f>f\d+) holds the finding (?P<g>f\d+)"))
def finding_in_frame(rules, world, f, g):
    """The page has the finding already: it is put in the frame."""
    rules.checker.found.remove(Finding(rules_world.RULE, **world.named[g]))
    world.named[g]["frame"] = world.named[f]
    rules.find(**world.named[g])


@given(parsers.re(r"no accessibility checker runs in the frame (?P<f>f\d+)"))
def frame_not_run_in(world, rules, f):
    own = world.named[f]
    rules.checker.closed.append((rules_world.FRAME, own) if own == rules_world.INNER else (own,))


@given(parsers.re(r"the page p\d+ has the frame (?P<f>f\d+)"))
def page_has_frame(world, f):
    assert world.named[f] in (rules_world.FRAME, rules_world.INNER)


@given(parsers.re(r"the frame (?P<f>f\d+) holds the frame (?P<g>f\d+)"))
def frame_in_frame(world, f, g):
    assert world.named[f] == rules_world.FRAME
    world.named[g] = rules_world.INNER


@given(parsers.re(r"no waiver waives the finding f\d+"))
def finding_not_waived(rules):
    assert rules.waivers == []


@given(parsers.re(r"a waiver (?P<w>w\d+)"))
def a_waiver(world, w):
    world.named[w] = {"reason": "The person said so."}


@given(parsers.re(r"the waiver (?P<w>w\d+) has no reason"))
def waiver_has_no_reason(world, w):
    del world.named[w]["reason"]


@given(parsers.re(r"the waiver w\d+ waives no finding"))
def waiver_waives_nothing(rules):
    assert rules.checker.found == []


@given(parsers.re(r"the registry r\d+ holds the waiver (?P<w>w\d+)"))
def registry_holds_waiver(world, rules, w):
    rules.waive(**world.named[w])


@given(parsers.re(r"a standing rule (?P<s>s\d+)"))
def a_standing_rule(world, s):
    world.named[s] = rules_world.RULE


@given(parsers.re(r"no accessibility checker runs the standing rule (?P<s>s\d+)"))
def rule_not_run(world, s):
    world.named[s] = rules_world.REMARKED


@given(parsers.re(r"the accessibility checker a\d+ runs the standing rule (?P<s>s\d+)"))
def rule_run(world, s):
    assert world.named[s] == rules_world.RULE


@given(parsers.re(r"the registry r\d+ holds the standing rule (?P<s>s\d+)"))
def registry_holds_rule(world, rules, s):
    if world.named[s] == rules_world.REMARKED:
        rules.remarked.append(world.named[s])
    assert '"%s"' % world.named[s] in rules.text()


@given(parsers.re(r"no finding has the standing rule s\d+"))
def rule_has_no_finding(rules):
    assert rules.checker.found == []


@when(parsers.re(r"the person checks the standing rules of the channel c\d+"))
def check_rules(rules):
    rules.check()


@then(parsers.re(r"the channels service names the standing rule (?P<s>s\d+)"))
def names_the_rule(world, rules, s):
    """In its fault where the check fails, else as one that was not run, which is not said to hold."""
    if world.run.returncode == 1:
        world.named[s] = rules_world.RULE
        assert "the standing rule `%s`" % rules_world.RULE in world.why()
        return
    assert (world.run.returncode, world.run.stderr) == (0, "")
    named, = rules.lines("not run: ")
    assert "the standing rule `%s`" % world.named[s] in named
    assert "that were run hold" in world.run.stdout.splitlines()[0]
    assert world.named[s] not in "".join(rules.lines("holds: "))


@then(parsers.re(r"the channels service returns the standing rule (?P<s>s\d+)"))
def returns_the_rule(world, rules, s):
    assert (world.run.returncode, world.run.stderr) == (0, "")
    assert "the standing rule `%s`" % world.named[s] in rules.lines("holds: ")


@then(parsers.re(r"the finding f\d+ has the standing rule (?P<s>s\d+)"))
def finding_has_rule(world, rules, s):
    assert [found.rule for found in rules.checker.found] == [world.named[s]]


@then(parsers.re(r"the channels service names the finding (?P<f>f\d+)"))
def names_the_finding(world, f):
    assert world.named[f]["what"] in world.why()


@then(parsers.re(r"the channels service returns the finding (?P<f>f\d+)"))
def returns_the_finding(world, rules, f):
    assert (world.run.returncode, world.run.stderr) == (0, "")
    returned, = rules.lines("uncertain: ")
    if f not in world.named:        # the scenario's name for what is returned
        world.named[f] = {"what": returned}
    assert world.named[f]["what"] in returned


@then(parsers.re(r"the certainty of the finding (?P<f>f\d+) is `uncertain`"))
def returned_as_uncertain(world, rules, f):
    assert rules.lines("uncertain: ") == [world.named[f]["what"]] and world.faults() == []


@then(parsers.re(r"the channels service names the frame (?P<f>f\d+)"))
def names_the_frame(world, rules, f):
    """In its fault where the check fails, else in the finding that is uncertain."""
    said = world.why() if world.run.returncode == 1 else "".join(rules.lines("uncertain: "))
    assert "in the frame `%s` of the page `%s`" % (world.named[f], PAGE) in said


@then(parsers.re(r"the channels service names the path (?P<p>p\d+)"))
def names_a_path(world, rules, p):
    returned, = rules.lines("uncertain: ")
    before, named, after = returned.split("`")[:3]
    assert before.endswith("in the frame ") and after.startswith(" of the page ")
    world.named[p] = named      # the scenario's name for what is said


@then(parsers.re(r"the frame (?P<f>f\d+) has the path (?P<p>p\d+)"))
def frame_has_path(world, f, p):
    assert world.named[f] == rules_world.INNER
    assert world.named[p] == "%s %s" % (rules_world.FRAME, rules_world.INNER)


@then(parsers.re(r"the channels service names the waiver w\d+"))
def names_the_waiver(world, rules):
    """In its fault where the check fails, else among the waivers that are unused."""
    said = world.why() if world.run.returncode == 1 else "".join(rules.lines("unused: "))
    assert "the waiver of the standing rule `%s` on the page `%s`" % (rules_world.RULE, PAGE) in said


@then(parsers.re(r"the channels service names the registry r\d+"))
def names_the_registry(world):
    assert "the registry `%s`" % rules_world.REGISTRY in world.why()


@then(parsers.re(r"the channels service names the accessibility checker a\d+"))
def names_the_checker(world):
    assert "no accessibility checker `%s`" % rules_world.CHECKER in world.why()
