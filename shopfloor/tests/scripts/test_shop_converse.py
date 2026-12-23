"""shop_converse's bindings of the shop agent (i1711, i1714, i1871, i1872, i1874), the node graph.toml binds and the
plugin's own: its answer binds the agent alone, its grants its route's (r30, r31), its judge and its pick may only
read (r8, r14, r17); the route read off
the judging agent's reply, and the items or the question off the picking one's; and the conversation run kept in the
shop's store (conversation_runs), its node runs that failed included."""
import json
import subprocess
from types import SimpleNamespace

import conversation_grants
import conversation_runs
import langgraph_log
import langgraph_target
import pytest
import shop_converse
from plumbing import layout, plugin_home
from plumbing.shop_refused import Refused


def bound(operation):
    return langgraph_target.contract(layout.of(plugin_home.HOME).folder)["nodes"][operation]


def test_the_shop_agents_answer_takes_its_grants_from_its_route():
    """shop-conversations r30, r31: the node binds the agent alone; the route's row gives the grants."""
    for binding in (bound(shop_converse.ANSWER), shop_converse.PLUGINS[shop_converse.ANSWER]):
        assert binding["agent"] == "shop-agent"
        assert not binding.get("permission_mode") and not binding.get("allowed_tools")


def test_the_answers_prompt_tells_the_exact_shop_command_its_grants_allow(tmp_path):
    """shop-conversations r30, r31: a route's Bash grants are the shop's commands under one exact prefix, so its prompt
    tells that prefix; any other spelling of a permitted command would be denied."""
    for route, (grants, _) in conversation_grants.ROUTES.items():
        bash = [tool for tool in grants.get("allowed_tools", []) if tool.startswith("Bash(")]
        if not bash or route == "build":
            continue
        sent = []

        def run(args, sent=sent, **_):
            sent.append(args)
            return subprocess.CompletedProcess(args, 0, json.dumps({"result": "Done."}), "")
        shop_converse.answer(tmp_path, "Hm.", "", run, route)
        prompt = sent[0][2]
        assert "`%s <command> ...`" % conversation_grants.SHOP in prompt, route
        for tool in bash:
            assert tool.startswith("Bash(%s " % conversation_grants.SHOP), route


def test_the_shop_agents_judge_is_bound_to_read_only():
    """shop-conversations r8: no tool that writes granted, nor declared by its agent."""
    for binding in (bound(shop_converse.JUDGE), shop_converse.PLUGINS[shop_converse.JUDGE]):
        assert binding["agent"] == "message-router"
        assert binding["permission_mode"] == "dontAsk"
        assert binding["allowed_tools"] == ["Read", "Glob", "Grep"]
    assert "\ntools: Read, Glob, Grep\n" in (plugin_home.AGENTS / "message-router.md").read_text(encoding="utf-8")


def judged(tmp_path, reply):
    """What judge gives of an agent whose reply is the text."""
    def run(args, **_):
        return subprocess.CompletedProcess(args, 0, json.dumps({"result": reply}), "")
    return shop_converse.judge(tmp_path, "Hm.", "", run)


def test_the_judges_route_is_the_last_line_of_its_reply(tmp_path):
    assert judged(tmp_path, "It asks why.\n\nroute: discuss") == "discuss"
    assert judged(tmp_path, "**route: `Shape`**") == "shape"


@pytest.mark.parametrize("reply", ["I cannot tell.", "route: elsewhere", "route: keep\nor perhaps not", ""])
def test_a_reply_that_names_no_route_fails_the_judgement(tmp_path, reply):
    with pytest.raises(Refused):
        judged(tmp_path, reply)


def test_the_shop_agents_pick_is_bound_as_its_judge():
    """shop-conversations r14, r17."""
    assert not {"Edit", "Write", "Bash"} & set(shop_converse.READS)
    for binding in (bound(shop_converse.PICK), shop_converse.PLUGINS[shop_converse.PICK]):
        assert (binding["agent"], binding["permission_mode"]) == ("item-picker", "dontAsk")
        assert binding["allowed_tools"] == shop_converse.READS
    assert "\ntools: Read, Glob, Grep\n" in (plugin_home.AGENTS / "item-picker.md").read_text(encoding="utf-8")


@pytest.fixture
def backlog(tmp_path, monkeypatch):
    """A backlog that holds i7 and i8 alone."""
    def find(_root, name):
        if name not in ("i7", "i8"):
            raise Refused("there is no item %s" % name)
        return SimpleNamespace(name=name)
    monkeypatch.setattr(shop_converse.backlog_items, "find", find)
    return tmp_path


@pytest.mark.parametrize("reply, items", [
    ("They are.\n\nitems: i7, i8", ["i7", "i8"]), ("**items: `i7`**", ["i7"]), ("items: i7, i7.", ["i7"])])
def test_the_picked_items_are_the_last_line_of_the_reply(backlog, reply, items):
    assert shop_converse.picked(backlog, reply) == items


def test_a_question_of_the_picking_agent_is_the_persons_to_answer(backlog):
    with pytest.raises(shop_converse.Asked, match="^Which one:\ni7 or i8\\?$"):
        shop_converse.picked(backlog, "Two fit.\n\nquestion: Which one:\ni7 or i8?")


@pytest.mark.parametrize("reply", ["I cannot tell.", "items:", "items: i9", "items: i7 and more", "items: i7\nor not"])
def test_a_reply_that_picks_no_item_of_the_backlog_fails_the_pick(backlog, reply):
    with pytest.raises(ValueError):
        shop_converse.picked(backlog, reply)


def test_a_conversation_run_keeps_its_node_runs_that_failed_too(tmp_path, monkeypatch):
    monkeypatch.setitem(langgraph_log.RUN_LOG, "folder", None)
    run = conversation_runs.opened(tmp_path, "Hm.", "Before.")
    with pytest.raises(Refused):
        judged(tmp_path, "I cannot tell.")
    conversation_runs.keep_route(run, "answer")
    kept, = conversation_runs.kept(tmp_path)
    assert (kept["conversation message"], kept["conversation handoff"]) == ("Hm.", "Before.")
    assert kept["conversation route"] == "answer"
    assert [(one["operation"], one["outcome"], one["reason"]) for one in kept["node runs"]] == [
        (shop_converse.JUDGE, "failed", "no route named")]


def test_each_conversation_run_is_kept_apart(tmp_path, monkeypatch):
    monkeypatch.setitem(langgraph_log.RUN_LOG, "folder", None)
    for message in ("One.", "One.", "Two."):
        conversation_runs.opened(tmp_path, message, "")
    assert sorted(one["conversation message"] for one in conversation_runs.kept(tmp_path)) == ["One.", "One.", "Two."]
