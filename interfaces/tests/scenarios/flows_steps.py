"""The steps of features/channels.feature that are of a channel's flows alone, taken into test_channels.py: the When runs
`channels check flows`."""
import pytest
from channels_world import PAGE
from flows_world import ABSENT, FLOW, MISSING, OTHER, STEP, TASK, Flows
from pytest_bdd import given, parsers, then, when


@pytest.fixture
def flows(world):
    return Flows(world)


@given(parsers.re(r"an? (?P<kind>flow|step|operation) (?P<n>[fso]\d+)"))
def a_part_of_a_flow(world, kind, n):
    world.named[n] = {"flow": FLOW, "step": STEP, "operation": ABSENT}[kind]


@given(parsers.re(r"the channel c\d+ has the flow (?P<f>f\d+)"))
def channel_has_flow(world, flows, f):
    assert 'name = "%s"' % world.named[f] in flows.channel_text()


@given(parsers.re(r"the channel c\d+ has no flow"))
def channel_has_no_flow(flows):
    flows.kept = False


@given(parsers.re(r"the channel c\d+ does not have the page (?P<p>p\d+)"))
def channel_has_not_page(world, flows, p):
    world.named[p] = MISSING
    assert 'name = "%s"' % MISSING not in flows.channel_text()


@given(parsers.re(r"the flow f\d+ does not reach the page (?P<p>p\d+)"))
def flow_does_not_reach(world, flows, p):
    world.named[p] = OTHER
    assert OTHER not in [step["enters"] for step in flows.steps]


@given(parsers.re(r"the flow f\d+ does not finish from the page (?P<p>p\d+)"))
def flow_does_not_finish_from(world, flows, p):
    """A page whose one step out enters it again, beside the step from the entry page to the done page."""
    world.named[p] = OTHER
    flows.steps[0]["leaves"] = flows.steps[0]["enters"] = OTHER
    flows.add(PAGE, flows.done[0])


@given(parsers.re(r"the flow f\d+ reaches the page (?P<p>p\d+)"))
def flow_reaches(world, flows, p):
    """By a step that enters it, so a page other than the entry page, which is left by a step."""
    if world.named[p] == flows.entry:
        world.named[p] = OTHER
    flows.add(flows.entry, world.named[p])


@given(parsers.re(r"the flow f\d+ does not end at the page (?P<p>p\d+)"))
def flow_does_not_end_at(world, flows, p):
    """A page the flow goes to beside its done page."""
    world.named[p] = OTHER
    flows.add(PAGE, OTHER)
    assert OTHER not in flows.done


@given(parsers.re(r"the flow f\d+ has the page (?P<p>p\d+)"))
def flow_has_page(world, flows, p):
    """By a step out of it, where the flow has it by nothing yet."""
    if world.named[p] not in flows.pages():
        flows.add(world.named[p], flows.done[0])


@given(parsers.re(r"no step of the flow f\d+ leaves the page (?P<p>p\d+)"))
def no_step_leaves(world, flows, p):
    assert world.named[p] not in [step["leaves"] for step in flows.steps]


@given(parsers.re(r"the flow f\d+ ends at the page (?P<p>p\d+)"))
def flow_ends_at(world, flows, p):
    flows.done.append(world.named[p])


@given(parsers.re(r"the flow f\d+ has the step (?P<s>s\d+)"))
def flow_has_step(world, flows, s):
    """And no other step but those the scenario's own lines before this one added."""
    assert [step["name"] for step in flows.steps] == [world.named[s], *flows.added]


@given(parsers.re(r"the step s\d+ leaves the page (?P<p>p\d+)"))
def step_leaves(world, flows, p):
    """The flow begins there where no step enters the page, so that the page is reached."""
    flows.steps[0]["leaves"] = world.named[p]
    if world.named[p] not in [step["enters"] for step in flows.steps]:
        flows.entry = world.named[p]


@given(parsers.re(r"the step s\d+ enters the page (?P<p>p\d+)"))
def step_enters(world, flows, p):
    """The flow ends there, so that the page is no dead end."""
    flows.steps[0]["enters"] = world.named[p]
    flows.done = [world.named[p]]


@given(parsers.re(r"the page (?P<p>p\d+) has no place"))
def page_has_no_place(world, flows, p):
    flows.unplaced = world.named[p]


@given(parsers.re(r"the step s\d+ has the operation (?P<o>o\d+)"))
def step_has_operation(world, flows, o):
    flows.steps[0]["operation"] = world.named[o]


@given(parsers.re(r"the surface s\d+ does not exist"))
def surface_does_not_exist(flows):
    flows.surface_kept = False


@given(parsers.re(r"the surface s\d+ exists"))
def surface_exists(flows):
    assert flows.surface_kept


@given(parsers.re(r"the surface s\d+ does not conform to the surface form"))
def surface_does_not_conform(flows):
    flows.surface_formed = False


@when(parsers.re(r"the person checks the flows of the channel c\d+"))
def check_flows(flows):
    flows.check()


@then(parsers.re(r"the channels service names the (?P<kind>flow|step|operation|surface) (?P<n>[fso]\d+)"))
def names_a_part_of_a_flow(world, kind, n):
    assert "the %s `%s`" % (kind, world.named[n]) in world.why()


@then(parsers.re(r"the channels service names the task (?P<t>t\d+)"))
def names_the_task(world, t):
    world.named[t] = TASK
    assert "the task `%s`" % TASK in world.why()


@then(parsers.re(r"the flow f\d+ has the task (?P<t>t\d+)"))
def flow_has_task(world, flows, t):
    assert '[flows.task]\nname = "%s"' % world.named[t] in flows.text()
