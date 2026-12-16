"""The step bindings of features/mail-client.feature on the progress of a conversation, an answer on its way while
the mail client is quit and the agent program that fails, bound into test_mail_client.py; the world is
mail_client_world's."""
import shlex

from pytest_bdd import given, parsers, then, when

from mail_client_world import drive, gate, kept, landed, row, snapped, store, written


def shown(progress):
    """The progress of a conversation as the mail client shows it."""
    return "answering…" if progress == "answering" else ""


@given(parsers.parse("the progress of the conversation {c} is `{value}`"))
def progress_already(world, c, value):
    if value == "answering":
        world["answering"].add(c)


@given(parsers.parse("no mail client shows the conversation {c}"))
def shown_by_none(world, c):
    world["shows"] = None


def write_and_quit(world, c, m):
    """The person writes the message m in the conversation c and quits the mail client before the agent answers it;
    once the answer has landed, the mail client starts again."""
    kept(world)
    world["answered"] = c
    drive(world, gate(world, False), *written(world, c, m), waiting=False, settle=False)
    assert world["ids"][c] in [n for n, _ in store().listed(world["dir"])
                               if store().progress(world["dir"], n) == "answering"], "answered before the quit"
    world["gate"].write_text("open\n")
    landed(world)
    drive(world)


def write_answered_later(world, m):
    """The person writes the message m in the conversation shown; what the mail client shows before the agent's
    answer lands is kept as `during`."""
    kept(world)
    world["answered"] = world["shows"]
    drive(world, gate(world, False), *written(world, world["shows"], m), snapped(world, "during"), gate(world, True),
          waiting=False)


@when(parsers.parse("the agent program fails on the message {m} in the conversation {c}"))
def agent_program_fails(world, monkeypatch, m, c):
    monkeypatch.setenv("STAND_IN_FAIL", "1")
    kept(world)
    world["answered"] = c
    drive(world, *written(world, c, m))


@then(parsers.parse("the mail client service sets the progress of the conversation {c} to `{value}`"))
def sets_progress(world, c, value):
    if value == "answering":        # while the answer is on its way, before it lands
        during = world["during"]
        assert during["kept"][world["ids"][c]] == "answering"
        assert row(world, c, during)["progress"] == shown("answering")
        assert during["progress"] == shown("answering")
        return
    assert store().progress(world["dir"], world["ids"][c]) == value
    assert row(world, c)["progress"] == shown(value)


@then(parsers.parse("the mail client service returns the progress of the conversation {c}"))
def returns_progress(world, c):
    screen = world.get("during") or world["screen"]
    progress = screen["kept"][world["ids"][c]] if "kept" in screen else store().progress(world["dir"], world["ids"][c])
    assert row(world, c, screen)["progress"] == shown(progress)
    assert any(r["progress"] == shown("answering") for r in screen["rows"]), screen["rows"]


@then("the mail client service names the agent program")
def names_agent_program(world):
    import agent
    assert "did not answer" in world["screen"]["status"]
    assert shlex.join(agent.command()) in world["screen"]["status"], world["screen"]["status"]
