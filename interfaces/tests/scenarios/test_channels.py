"""The steps of features/channels.feature: a When runs `channels check` with a fake browser, a Then reads its exit and its
output. The steps of the standing rules alone are in rules_steps.py, those of the flows alone in flows_steps.py."""
import pytest
import rules_world
from channels_world import ADDRESS, BROWSER, CHANNEL, PACKAGE, PAGE, PLACE, SURFACE, World
from flows_steps import *  # noqa: F401,F403  the steps are fixtures pytest-bdd finds by their names here
from pytest_bdd import given, parsers, scenarios, then, when
from rules_steps import *  # noqa: F401,F403  the steps are fixtures pytest-bdd finds by their names here

scenarios("channels.feature")


@pytest.fixture
def world(tmp_path):
    return World(tmp_path)


@given(parsers.re(r"an? (?P<kind>page|place|surface|channel|address|browser) (?P<n>[a-z]\d+)"))
def a_thing(world, kind, n):
    world.named[n] = {"page": PAGE, "place": PLACE, "surface": SURFACE, "channel": CHANNEL, "address": ADDRESS,
                      "browser": BROWSER}[kind]


@given(parsers.re(r"the page (?P<p>p\d+) exists"))
def page_exists(world, p):
    assert world.page == world.named[p] == PAGE


@given(parsers.re(r"the page (?P<p>p\d+) does not exist"))
def page_does_not_exist(world, p):
    world.page = world.named[p] = "drafts"


@given(parsers.re(r"the channel (?P<c>c\d+) does not exist"))
def channel_does_not_exist(world, c):
    world.channel = world.named[c] = "terminal"


@given(parsers.re(r"the browser (?P<b>b\d+) exists"))
def browser_exists(world, b):
    assert world.drawings.browser


@given("no browser exists")
def no_browser(world):
    world.drawings.browser = False


@given(parsers.re(r"the reachability of the address (?P<a>a\d+) is `not reachable`"))
def address_does_not_answer(world, a):
    world.drawings.answers = False


@given(parsers.re(r"the reachability of the address (?P<a>a\d+) is `reachable`"))
def address_answers(world, a):
    assert world.drawings.answers


@given(parsers.re(r"the loading of the address (?P<a>a\d+) is `not loaded`"))
def page_does_not_finish_loading(world, a):
    world.drawings.loads = False


@given(parsers.re(r"the page (?P<p>p\d+) has the place (?P<q>p\d+)"))
def page_has_place(world, p, q):
    assert 'name = "%s"' % world.named[q] in world.channel_text()


@given(parsers.re(r"the place (?P<p>p\d+) has the surface (?P<s>s\d+)"))
def place_has_surface(world, p, s):
    assert 'surface = "%s"' % world.named[s] in world.channel_text()


@given(parsers.re(r"a surface state (?P<s>s\d+)"))
def a_surface_state(world, s):
    named = [state for state in world.named.values() if isinstance(state, dict) and "kind" in state]
    world.named[s] = world.states[len(named)]     # each name another state


@given(parsers.re(r"the surface (?P<s>s\d+) has the surface state (?P<t>s\d+)"))
def surface_has_state(world, s, t):
    assert world.named[t] in world.states


@given(parsers.re(r"the kind of the surface state (?P<s>s\d+) is `(?P<kind>\w+)`"))
def kind_of_state(world, s, kind):
    """The state is the surface's only one of the kind: one that was of it takes the kind this one had."""
    had = world.named[s]["kind"]
    for state in world.states:
        if state["kind"] == kind:
            state["kind"] = had
    world.named[s]["kind"] = kind


@given(parsers.re(r"the applicability of the surface state (?P<s>s\d+) is `not applicable`"))
def state_does_not_apply(world, s):
    world.named[s].update(applies=False, reason="The person always keeps a note.")


@given(parsers.re(r"no surface state of the surface (?P<s>s\d+) whose kind is `(?P<kind>\w+)` exists"))
def no_state_of_the_kind(world, s, kind):
    world.states = [state for state in world.states if state["kind"] != kind]


@given(parsers.re(r"an element (?P<e>e\d+)"))
def an_element(world, e):
    world.named[e] = "note"


@given(parsers.re(r"the surface state (?P<s>s\d+) holds the element (?P<e>e\d+)"))
def state_holds(world, s, e):
    assert world.named[e] in world.named[s]["shows"]


@given(parsers.re(r"a drawing (?P<d>d\d+)"))
def a_drawing(world, d):
    world.named[d] = world.inside


@given(parsers.re(r"the drawing (?P<d>d\d+) does not hold the element (?P<e>e\d+)"))
def drawing_does_not_hold(world, d, e):
    world.outside.append(world.named[d].pop(world.named[e]))     # drawn on the page, though not in the place


@given(parsers.re(r"the place (?P<p>p\d+) has the drawing (?P<d>d\d+)"))
def place_has_drawing(world, p, d):
    assert world.place_drawn and world.named[d] is world.inside


@given(parsers.re(r"the place (?P<p>p\d+) has no drawing"))
def place_has_no_drawing(world, p):
    world.place_drawn = False


@given(parsers.re(r"no role of the place (?P<p>p\d+) concerns the element (?P<e>e\d+)"))
def no_role_concerns(world, p, e):
    del world.said[world.named[e]]


@when(parsers.re(r"the person checks the page (?P<p>p\d+)"
                 r"(?: with (?:the channel c\d+|the address a\d+|the channel c\d+ and the address a\d+ and a kind))?"))
def check(world, p):
    world.check()


@when(parsers.re(r"the person checks the page (?P<p>p\d+) with the kind `+(?P<kind>\w+)`+"))
def check_kind(world, p, kind):
    world.check(kind)


@then("the channels service completes this request")
def completes(world, rules, flows):
    assert (world.run.returncode, world.run.stderr) == (0, "")
    if flows.checked:
        assert world.run.stdout == "the flows of the channel `%s` have no fault\n" % CHANNEL
        return
    if rules.checker.asked:
        assert world.run.stdout == rules_world.HOLD
        assert rules.checker.asked == [(ADDRESS, (rules_world.RULE, rules_world.OTHER))]
        return
    assert "the page `%s` passes" % PAGE in world.run.stdout and world.faults() == []
    assert world.drawings.asked == [ADDRESS]


@then("the channels service fails this check")
def fails(world):
    assert (world.run.returncode, world.run.stderr) == (1, "")
    assert len(world.faults()) == 1, world.run.stdout


@then("the channels service refuses this request")
def refuses(world):
    assert (world.run.returncode, world.run.stdout) == (2, "")


@then(parsers.re(r"the channels service names the (?P<kind>element|place) (?P<n>[ep]\d+)"))
def names_in_a_fault(world, kind, n):
    assert "the %s `%s`" % (kind, world.named[n]) in world.faults()[0]


@then("the channels service names the kind")
def names_the_kind(world):
    assert "the kind `%s`" % world.kind in world.faults()[0]


@then(parsers.re(r"the channels service names the (?P<kind>page|address|channel) (?P<n>[pac]\d+)"))
def names_in_the_reason(world, kind, n):
    assert "the %s `%s`" % (kind, world.named[n]) in world.why()


@then(parsers.re(r"the channels service names the reachability of the address (?P<a>a\d+)"))
def names_the_reachability(world, a):
    assert "the address `%s` answers" % world.named[a] in world.why()


@then(parsers.re(r"the channels service names the loading of the address (?P<a>a\d+)"))
def names_the_loading(world, a):
    assert "its page does not finish loading" in world.why()


@then(parsers.re(r"the channels service names the browser (?P<b>b\d+)"))
def names_the_browser(world, b):
    world.named[b] = BROWSER
    assert "no browser `%s`" % BROWSER in world.run.stderr


@then(parsers.re(r"the channels service names the browser package (?P<b>b\d+)"))
def names_the_package(world, b):
    world.named[b] = PACKAGE
    assert "the package `%s`" % PACKAGE in world.run.stderr


@then(parsers.re(r"the browser (?P<b>b\d+) has the browser package (?P<c>b\d+)"))
def browser_has_package(world, b, c):
    assert "no browser `%s`, which the package `%s` installs" % (world.named[b], world.named[c]) in world.run.stderr
