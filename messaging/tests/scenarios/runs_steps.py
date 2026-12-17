"""The steps of features/runs.feature on what a started run returns and on what a conversation never holds
(test_runs.py binds them): the shop's repository with its skills and directives, kept before the watcher starts a run;
the last message the shop agent answered in a run started on the shop's conversation; the branch and the effects of a
run started again after a lost one; and a run taken through a node's answer, whose state and node response its
conversation never holds."""
import json
from pathlib import Path

from pytest_bdd import given, parsers, then

from mail_client_world import folder, store
from runs_world import kept_runs, mailboxes, runs


def keep_shop(world):
    """The shop's repository, its skills a folder each with a SKILL.md, its directives a file each with its status,
    and the shop kept as a participant with that repository; a skill it does not have is in another repository."""
    repository = world["dir"] / "shop-repository"
    elsewhere = world["dir"] / "another-repository"
    for s, has in world["skills"].items():
        skill = (repository if has else elsewhere) / ".claude" / "skills" / ("skill-" + s)
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("---\nname: skill-%s\n---\n\nThe skill %s.\n" % (s, s))
    directives = repository / ".shop" / "directives"
    directives.mkdir(parents=True, exist_ok=True)
    for at, (d, status) in enumerate(sorted(world["directives"].items()), start=1):
        (directives / ("%d.md" % at)).write_text(
            "---\nid: directive/shop/directive-%d\nkind: directive\nstatus: %s\ndate: 2026-12-16\nquote: quote-%d\n"
            "---\n\n# directive-%d\n\n> The words of %s\n" % (at, status, at, at, d))
        world["named"][d] = "directive-%d" % at
    world["shop"]["repository"] = repository
    if not world["shop"].get("unregistered"):
        mailboxes().register(world["dir"], "shop", repository)


@given(parsers.parse("the conversation {c} is with the shop"))
def with_the_shop(rw, c):
    rw["with"].setdefault(c, []).append("shop")
    rw["shop"]["is"] = True
    rw["held"].append((c, "to the shop"))
    rw["messages"]["to the shop"] = "A message to the shop"


@given(parsers.parse("a skill {s}"))
def a_skill(rw, s):
    rw["skills"][s] = False


@given(parsers.parse("the shop has the skill {s}"))
def shop_has_skill(rw, s):
    rw["skills"][s] = True


@given(parsers.parse("the shop does not have the skill {s}"))
def shop_has_not_skill(rw, s):
    assert not rw["skills"][s]


@given(parsers.parse("a directive {d}"))
def a_directive(rw, d):
    rw["directives"][d] = None


@given(parsers.parse("the shop has the directive {d}"))
def shop_has_directive(rw, d):
    pass


@given(parsers.parse("the status of the directive {d} is `{value}`"))
def directive_status(rw, d, value):
    rw["directives"][d] = value


@given(parsers.parse("a run state {r}"))
def a_run_state(rw, r):
    pass


@given(parsers.parse("a node response {n}"))
def a_node_response(rw, n):
    pass


def taken_through(world, c):
    """A run started on the conversation c and taken through its node's answer: its state as it held it, and the node
    response it logged."""
    world["held"].append((c, "asked"))
    world["messages"]["asked"] = "A message the run answers"
    kept_runs(world)
    started = runs().start(world["dir"], world["ids"][c])
    response = runs().answer(started.run, node="answer")
    world["state"], world["response"] = dict(started.state), response
    world["started"] = started


@given(parsers.parse("the conversation {c} holds the run state {r}"))
def holds_run_state(rw, c, r):
    taken_through(rw, c)
    rw["of"] = c


@given(parsers.parse("the conversation {c} holds the node response {n}"))
def holds_node_response(rw, c, n):
    taken_through(rw, c)
    rw["of"] = c


def conversation_files(world):
    """The name and the text of every file of the conversation's folder."""
    return {p.name: p.read_text() for p in folder(world, world["of"]).iterdir()}


def only_messages(world):
    """The conversation's folder holds its subject and its messages, the one the person wrote and the agent's answer,
    and nothing else."""
    files = conversation_files(world)
    assert set(files) == {"subject.txt", "001-person.txt", "002-agent.txt"}, sorted(files)
    assert store().messages(world["dir"], world["ids"][world["of"]]) == [
        ("person", world["messages"]["asked"]), ("agent", world["response"]["response"])]
    return files


@then(parsers.parse("the runs service does not keep the run state {r}"))
def keeps_no_run_state(rw, r):
    files = only_messages(rw)
    assert rw["state"]
    for value in rw["state"].values():
        assert all(str(value) not in text for text in files.values()), value
    assert all(str(rw["started"].run) not in text for text in files.values())


@then(parsers.parse("the runs service does not keep the node response {n}"))
def keeps_no_node_response(rw, n):
    files = only_messages(rw)
    assert runs().responses(rw["started"].run) == [rw["response"]]
    assert all(json.dumps(rw["response"]) not in text and '"node"' not in text for text in files.values())


@then(parsers.parse("the runs service returns the branch {b}"))
def returns_branch(rw, b):
    assert rw["started"].branch == rw["branches"][b]


@then("the runs service does not return a node response")
def returns_no_node_response(rw):
    lost = [r["response"] for run in rw["runs"].values() for r in runs().responses(run)]
    assert lost and all(text not in repr(rw["started"]) for text in lost)


@then(parsers.parse("the runs service sets the status of the effect {e} to `{value}`"))
def effect_set(rw, e, value):
    owner = rw["effects"][e] or "other-" + e
    assert runs().effects(rw["runs"][owner])["effect " + e] == value


@then(parsers.parse("the runs service does not set the status of the effect {e} to `{value}`"))
def effect_not_set(rw, e, value):
    owner = rw["effects"][e] or "other-" + e
    assert value != "pending"
    assert runs().effects(rw["runs"][owner])["effect " + e] == "pending"


@then(parsers.parse("the shop has the repository {r}"))
def shop_repository(rw, r):
    assert mailboxes().repository(rw["dir"], "shop") == rw["shop"]["repository"]
    rw["named"][r] = rw["shop"]["repository"]


@then(parsers.parse("the repository {r} holds the run {run}"))
def repository_holds(rw, r, run):
    assert rw["named"][r] in rw["runs"][run].parents


@then(parsers.parse("the runs service returns the skill {s}"))
def returns_skill(rw, s):
    assert "skill-" + s in rw["started"].skills


@then(parsers.parse("the runs service does not return the skill {s}"))
def returns_not_skill(rw, s):
    assert (rw["dir"] / "another-repository" / ".claude" / "skills" / ("skill-" + s)).is_dir()
    assert "skill-" + s not in rw["started"].skills


@then(parsers.parse("the runs service answers the last message {m} through the shop agent"))
def answers_through_shop_agent(rw, m):
    """The run started answered the conversation's last message through the shop agent, in an agent run in the
    shop's repository given that message."""
    import shop_agent
    answered = rw["started"].answered
    assert answered is not None and "agent run" in answered, answered
    agent_run = Path(answered["agent run"])
    assert rw["shop"]["repository"].resolve() in agent_run.resolve().parents
    rw["named"][m] = shop_agent.message_of(agent_run)
    assert shop_agent.answer_of(agent_run) == answered["response"]


@then(parsers.parse("the conversation {c} has the last message {m}"))
def has_last_message(rw, c, m):
    """The message answered is the conversation's last of the person's, and the shop agent's answer follows it."""
    assert rw["named"][m] == rw["messages"]["to the shop"]
    assert store().messages(rw["dir"], rw["ids"][c])[-2:] == [("person", rw["named"][m]),
                                                                ("agent", rw["started"].answered["response"])]


@then(parsers.parse("the runs service returns the directive {d}"))
def returns_directive(rw, d):
    assert (rw["named"][d], "The words of " + d) in rw["started"].directives


@then(parsers.parse("the runs service does not return the directive {d}"))
def returns_not_directive(rw, d):
    assert all(name != rw["named"][d] for name, _ in rw["started"].directives)
