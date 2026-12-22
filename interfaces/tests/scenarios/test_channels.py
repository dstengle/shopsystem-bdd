"""The steps of features/channels.feature that the standing rules and the flows share: a Then reads the exit and the output of
the check run. The steps of the standing rules alone are in rules_steps.py, those of the flows alone in flows_steps.py."""
import pytest
import rules_world
from channels_world import ADDRESS, CHANNEL, PAGE, PLACE, SURFACE, World
from flows_steps import *  # noqa: F401,F403  the steps are fixtures pytest-bdd finds by their names here
from pytest_bdd import given, parsers, scenarios, then
from rules_steps import *  # noqa: F401,F403  the steps are fixtures pytest-bdd finds by their names here

scenarios("channels.feature")


@pytest.fixture
def world(tmp_path):
    return World(tmp_path)


@given(parsers.re(r"an? (?P<kind>page|place|surface|channel|address) (?P<n>[a-z]\d+)"))
def a_thing(world, kind, n):
    world.named[n] = {"page": PAGE, "place": PLACE, "surface": SURFACE, "channel": CHANNEL, "address": ADDRESS}[kind]


@given(parsers.re(r"the channel (?P<c>c\d+) does not exist"))
def channel_does_not_exist(world, c):
    world.channel = world.named[c] = "terminal"


@given(parsers.re(r"the reachability of the address (?P<a>a\d+) is `not reachable`"))
def address_does_not_answer(world, a):
    world.served.answers = False


@given(parsers.re(r"the reachability of the address (?P<a>a\d+) is `reachable`"))
def address_answers(world, a):
    assert world.served.answers


@given(parsers.re(r"the loading of the address (?P<a>a\d+) is `not loaded`"))
def page_does_not_finish_loading(world, a):
    world.served.loads = False


@given(parsers.re(r"the page (?P<p>p\d+) has the place (?P<q>p\d+)"))
def page_has_place(world, p, q):
    assert 'name = "%s"' % world.named[q] in world.channel_text()


@given(parsers.re(r"the place (?P<p>p\d+) has the surface (?P<s>s\d+)"))
def place_has_surface(world, p, s):
    assert 'surface = "%s"' % world.named[s] in world.channel_text()


@then("the channels service completes this request")
def completes(world, rules, flows):
    assert (world.run.returncode, world.run.stderr) == (0, "")
    if flows.checked:
        assert world.run.stdout == "the flows of the channel `%s` have no fault\n" % CHANNEL
        return
    assert world.run.stdout == rules_world.HOLD
    assert rules.checker.asked == [(ADDRESS, (rules_world.RULE, rules_world.OTHER))]


@then("the channels service fails this check")
def fails(world):
    assert (world.run.returncode, world.run.stderr) == (1, "")
    assert len(world.faults()) == 1, world.run.stdout


@then("the channels service refuses this request")
def refuses(world):
    assert (world.run.returncode, world.run.stdout) == (2, "")


@then(parsers.re(r"the channels service names the (?P<kind>page|address|channel) (?P<n>[pac]\d+)"))
def names_in_the_reason(world, kind, n):
    assert "the %s `%s`" % (kind, world.named[n]) in world.why()


@then(parsers.re(r"the channels service names the reachability of the address (?P<a>a\d+)"))
def names_the_reachability(world, a):
    assert "the address `%s` answers" % world.named[a] in world.why()


@then(parsers.re(r"the channels service names the loading of the address (?P<a>a\d+)"))
def names_the_loading(world, a):
    assert "its page does not finish loading" in world.why()
