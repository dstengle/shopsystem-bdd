"""flow_file and flows_command: a flow that is not of the form is not checked, and says what is wrong; and how the search
goes round a loop, names a page the flow cannot be finished from and takes what a surface offers."""
import flows_command
import pytest
from channels_world import CHANNEL, PAGE, SURFACE, World
from flow_file import Flow, Step
from flows_world import ABSENT, BESIDE, DONE, FLOW, MISSING, OPERATION, OTHER, STEP, Flows, run_flows


@pytest.fixture
def flows(tmp_path):
    return Flows(World(tmp_path))


@pytest.mark.parametrize("said, planted, why", [
    ('entry = "notes"\n', "", "the flow `tidy-up` has no entry"),
    ('entry = "notes"\n', 'entry = "notes"\nstart = "notes"\n', "the flow `tidy-up` has no key start"),
    ('done = ["removed"]\n', "", "done of the flow `tidy-up` is not a list of one or more page names"),
    ('done = ["removed"]\n', "done = [1]\n", "done of the flow `tidy-up` is not a list of one or more page names"),
    ('outcome = "The note is no longer kept."\n', "", "the task of the flow `tidy-up` has no outcome"),
    ('leaves = "notes"\n', "", "the step `remove-it` has no leaves"),
    ('operation = "notes.remove"\n', "", "the step `remove-it` has no operation"),
    ('operation = "notes.remove"\n', 'operation = "notes.remove"\nguard = " "\n', "the step `remove-it` has no guard"),
])
def test_a_flow_of_another_form_is_not_checked(flows, said, planted, why):
    text = flows.channel_text()
    assert said in text
    flows.world.write("channels", CHANNEL, text.replace(said, planted))
    done = run_flows(flows.world.root)
    assert (done.returncode, done.stdout) == (2, "")
    assert "the channel `%s` is not of the channel form: %s" % (CHANNEL, why) in done.stderr


def test_a_flow_with_no_steps_is_not_checked(flows):
    flows.steps = []
    assert flows.check().returncode == 2 and "the flow `%s` has no steps" % FLOW in flows.world.run.stderr


def test_a_step_said_twice_is_not_checked(flows):
    flows.steps *= 2
    assert flows.check().returncode == 2 and "the step `%s` is said twice" % STEP in flows.world.run.stderr


def test_a_loop_is_searched_once(flows):
    flows.add(PAGE, OTHER)
    flows.add(OTHER, PAGE)
    assert flows.check().returncode == 0


UNFINISHED = "the page `%s` of the flow `tidy-up` cannot be finished from: no done page can be reached from it"
DEAD_END = "the page `%s` of the flow `tidy-up` is a dead end: no step leaves it, and it is no done page"


@pytest.mark.parametrize("ways, found", [
    ([("a", "d"), ("a", "b"), ("b", "c"), ("c", "b")], [UNFINISHED % "b", UNFINISHED % "c"]),
    ([("a", "d"), ("a", "b"), ("b", "b")], [UNFINISHED % "b"]),
    ([("a", "d"), ("a", "b"), ("b", "c")], [UNFINISHED % "b", DEAD_END % "c"]),
    ([("a", "d"), ("d", "b"), ("b", "a")], []),
])
def test_each_page_reached_that_gets_to_no_done_page_is_named_once(ways, found):
    steps = tuple(Step("%s-%s" % way, *way, "notes.remove") for way in ways)
    flow = Flow(FLOW, "Remove a note", "The note is no longer kept.", "a", ("d",), steps)
    pages = dict.fromkeys("abcd", ("list",))
    assert flows_command.faults(flow, pages, dict.fromkeys("abcd", {"notes.remove"})) == found


UNPLACED = "the page `d` of the flow `tidy-up` has no place, and it is a done page"


@pytest.mark.parametrize("ways, found", [
    ([("a", "d")], [UNPLACED]),
    ([("a", "d"), ("d", "a")], [UNPLACED]),
    ([("a", "c")], ["the page `d` of the flow `tidy-up` is not reached from its entry page `a`: it is a done page, so the "
                    "task `Remove a note` cannot be finished there"]),
])
def test_a_done_page_with_no_place_is_a_fault_where_it_is_reached(ways, found):
    steps = tuple(Step("%s-%s" % way, *way, "notes.remove") for way in ways)
    done = ("c", "d") if ("a", "c") in ways else ("d",)
    flow = Flow(FLOW, "Remove a note", "The note is no longer kept.", "a", done, steps)
    pages = {"a": ("list",), "c": ("list",), "d": ()}
    assert flows_command.faults(flow, pages, dict.fromkeys("acd", {"notes.remove"})) == found


def test_a_page_reached_from_a_page_not_reached_is_not_reached(flows):
    flows.steps[0]["leaves"] = OTHER
    assert flows.check().returncode == 1
    found = "\n".join(flows.world.faults())
    assert "the page `%s` of the flow `%s` is not reached" % (DONE, FLOW) in found
    assert "the page `%s` of the flow `%s` is not reached" % (OTHER, FLOW) in found


def test_an_operation_offered_in_a_state_that_does_not_apply_is_not_offered(flows):
    flows.world.states[1].update(offers=[ABSENT], applies=False, reason="The person always keeps a note.")
    flows.steps[0]["operation"] = ABSENT
    assert flows.check().returncode == 1
    fault, = flows.world.faults()
    assert "leaves the page `%s`, where no surface offers that operation" % PAGE in fault


def test_each_page_of_a_flow_whose_surface_does_not_exist_is_a_fault_beside_the_others(flows):
    flows.steps[0]["enters"] = MISSING
    flows.world.write("channels", CHANNEL, flows.channel_text())
    done = run_flows(flows.world.root)
    assert (done.returncode, done.stderr) == (1, "")
    assert "- the surface `%s` of the page `%s` does not exist\n" % (SURFACE, PAGE) in done.stdout
    assert "- the surface `%s` of the page `%s` does not exist\n" % (BESIDE, DONE) in done.stdout
    assert "enters the page `%s`, which the channel does not have" % MISSING in done.stdout
    assert "the page `%s` of the flow `%s` is not reached" % (DONE, FLOW) in done.stdout
    assert OTHER not in done.stdout     # a page of the channel that no flow has


@pytest.mark.parametrize("operation, offered", [(OPERATION, True), (ABSENT, False)])
def test_a_step_is_held_to_the_surfaces_kept_of_a_page_that_has_a_missing_one(flows, operation, offered):
    flows.steps[0]["operation"] = operation
    flows.check()       # it writes the surfaces of the first places
    place = '[[pages.places]]\nname = "aside"\nsurface = "reminders"\nrole = "complementary"\n'
    flows.world.write("channels", CHANNEL,
                      flows.channel_text().replace("[[pages.places]]\n", place + "[[pages.places]]\n", 1))
    done = run_flows(flows.world.root)
    assert (done.returncode, done.stderr) == (1, "")
    missing = "- the surface `reminders` of the page `%s` does not exist" % PAGE
    wrong = ("- the step `%s` of the flow `%s`, by the operation `%s`, leaves the page `%s`, where no surface offers that "
             "operation" % (STEP, FLOW, operation, PAGE))
    assert done.stdout.splitlines()[1:] == [missing] + ([] if offered else [wrong])
