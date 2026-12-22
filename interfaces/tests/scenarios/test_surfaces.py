"""The steps of features/surfaces.feature: a When runs `surfaces check`, a Then reads its exit and its output."""
import re

import pytest
from pytest_bdd import given, parsers, scenarios, then, when
from surfaces_world import CONTEXT, MODULE, SURFACE, World

scenarios("surfaces.feature")

ABSENT = {"object": "reminder", "attribute": "note.colour", "operation": "notes.archive"}
# What the parts a scenario names stand for, in order: the first of each is in MODULE, the others in MORE.
HELD = {"object": ["note", "tag", "folder", "link"],
        "attribute": ["note.status", "tag.length", "folder.size", "link.target"],
        "operation": ["notes.remove"]}


@pytest.fixture
def world(tmp_path):
    return World(tmp_path)


@given(parsers.re(r"a surface (?P<s>s\d+)"))
def a_surface(world, s):
    world.named[s] = SURFACE


@given(parsers.re(r"the surface (?P<s>s\d+) exists"))
def surface_exists(world, s):
    world.exists = True


@given(parsers.re(r"the surface (?P<s>s\d+) does not exist"))
def surface_does_not_exist(world, s):
    world.exists = False


@given(parsers.re(r"a domain model (?P<d>d\d+)"))
def a_domain_model(world, d):
    world.named[d] = CONTEXT


@given(parsers.re(r"the surface (?P<s>s\d+) has the domain model (?P<d>d\d+)"))
def surface_has_model(world, s, d):
    assert 'context = "%s"' % world.named[d] in world.surface()


@given(parsers.re(r"the legibility of the domain model (?P<d>d\d+) is `readable`"))
def model_is_readable(world, d):
    assert (world.spec / "modules" / "notes.md").read_text() == MODULE


@given(parsers.re(r"no domain model of the surface (?P<s>s\d+) whose legibility is `readable` exists"))
def no_readable_model(world, s):
    (world.spec / "index.md").unlink()


@given(parsers.re(r"a surface state (?P<s>s\d+)"))
def a_surface_state(world, s):
    world.named[s] = world.state("filled")


@given(parsers.re(r"the surface (?P<s>s\d+) has the surface state (?P<t>s\d+)"))
def surface_has_state(world, s, t):
    assert world.named[t] in world.states


@given(parsers.re(r"an (?P<kind>object|attribute|operation) (?P<o>[oa]\d+)"))
def a_part_of_a_model(world, kind, o):
    world.named[o] = next(name for name in HELD[kind] if name not in world.named.values())
    if world.named[o] != HELD[kind][0]:
        world.hold_more()


@given(parsers.re(r"the domain model (?P<d>d\d+) does not hold the (?P<kind>object|attribute|operation) (?P<o>[oa]\d+)"))
def model_does_not_hold(world, d, kind, o):
    world.named[o] = ABSENT[kind]
    assert ABSENT[kind].rpartition(".")[2] not in MODULE


@given(parsers.re(r"the surface state (?P<s>s\d+) shows the (?:object|attribute) (?P<o>[oa]\d+)"))
def state_shows(world, s, o):
    world.named[s]["shows"].append(world.named[o])


@given(parsers.re(r"the surface state (?P<s>s\d+) does not show the (?:object|attribute) (?P<o>[oa]\d+)"))
def state_does_not_show(world, s, o):
    assert world.named[o] not in world.named[s]["shows"]


@given(parsers.re(r"the surface state (?P<s>s\d+) offers the operation (?P<o>o\d+)"))
def state_offers(world, s, o):
    if world.named[o] not in world.named[s]["offers"]:
        world.named[s]["offers"].append(world.named[o])


@given(parsers.re(r"a refusal (?P<r>r\d+)"))
def a_refusal(world, r):
    world.named[r] = "note already removed"


@given(parsers.re(r"the operation (?P<o>o\d+) has the refusal (?P<r>r\d+)"))
def operation_has_refusal(world, o, r):
    operation = world.named[o].partition(".")[2]
    assert re.search(r"operation %s\(.*refused: %s" % (operation, world.named[r]), MODULE)


@given(parsers.re(r"no surface state concerns the operation (?P<o>o\d+)"))
def no_state_concerns(world, o):
    world.states = [s for s in world.states if s.get("concerns") != world.named[o]]


@given(parsers.re(r"no surface state of the surface (?P<s>s\d+) whose kind is `(?P<kind>\w+)` exists"))
def no_state_of_kind(world, s, kind):
    world.drop(kind)


@given(parsers.re(r"the applicability of the surface state (?P<s>s\d+) is `applicable`"))
def state_applies(world, s):
    assert world.named[s].get("applies", True)


@given(parsers.re(r"the applicability of the surface state (?P<s>s\d+) is `not applicable`"))
def state_does_not_apply(world, s):
    """It shows and offers nothing and has its reason, so that a fault is of what the scenario then says of it."""
    world.named[s].update(applies=False, reason="The person never keeps a note.", shows=[], offers=[])


@given(parsers.re(r"the surface state (?P<s>s\d+) has no reason"))
def state_has_no_reason(world, s):
    world.named[s].pop("reason", None)


@when(parsers.re(r"the person checks the surface (?P<s>s\d+)"))
def check(world, s):
    world.check()


@then("the surfaces service completes this request")
def completes(world):
    assert (world.run.returncode, world.run.stderr) == (0, "")
    assert SURFACE in world.run.stdout and world.faults() == []


@then("the surfaces service fails this check")
def fails(world):
    assert (world.run.returncode, world.run.stderr) == (1, "")
    assert len(world.faults()) == 1, world.run.stdout


@then("the surfaces service refuses this request")
def refuses(world):
    assert (world.run.returncode, world.run.stdout) == (2, "")


@then(parsers.re(r"the surfaces service names the (?P<kind>object|attribute|operation) (?P<o>[oa]\d+)"))
def names_a_part(world, kind, o):
    assert "the %s `%s`" % (kind, world.named[o]) in world.faults()[0]


@then(parsers.re(r"the surfaces service does not name the (?:object|attribute) (?P<o>[oa]\d+)"))
def does_not_name_a_part(world, o):
    assert "`%s`" % world.named[o] not in world.run.stdout


@then(parsers.re(r"the surfaces service names the surface state (?P<s>s\d+)"))
def names_a_state(world, s):
    kind = re.search(r"surface state `(\w+)`", world.faults()[0]).group(1)
    assert kind == world.named.setdefault(s, {"kind": kind})["kind"]


@then(parsers.re(r"the kind of the surface state (?P<s>s\d+) is `(?P<kind>\w+)`"))
def kind_of_state(world, s, kind):
    assert world.named[s]["kind"] == kind


@then(parsers.re(r"the surfaces service names the surface (?P<s>s\d+)"))
def names_the_surface(world, s):
    assert "the surface `%s`" % world.named[s] in world.run.stderr


@then(parsers.re(r"the surfaces service names the bounded context (?P<b>b\d+)"))
def names_the_context(world, b):
    world.named[b] = re.search(r"the bounded context `([^`]+)`", world.run.stderr).group(1)


@then(parsers.re(r"the surface (?P<s>s\d+) has the bounded context (?P<b>b\d+)"))
def surface_has_context(world, s, b):
    assert 'context = "%s"' % world.named[b] in world.file.read_text()
