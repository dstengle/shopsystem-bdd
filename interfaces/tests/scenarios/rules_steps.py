"""The steps of features/channels.feature that are of a channel's standing rules alone, taken into test_channels.py: the
When runs `channels check rules` with a fake accessibility checker."""
import pytest
import rules_world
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


@when(parsers.re(r"the person checks the standing rules of the channel c\d+"))
def check_rules(rules):
    rules.check()


@then(parsers.re(r"the channels service names the standing rule (?P<s>s\d+)"))
def names_the_rule(world, s):
    world.named[s] = rules_world.RULE
    assert "the standing rule `%s`" % rules_world.RULE in world.why()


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
    assert world.named[f]["what"] in returned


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
