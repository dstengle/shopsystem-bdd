"""The handoff of a conversation (scripts/handoff.py) within its budget: it always holds the first message (runs#r11),
the latest turns, taken newest first while the budget holds them (runs#r12), the partial work of an interrupted turn
(runs#r13) and every key outcome (runs#r14), and references every other message; the budget is 16000 tokens unless
set, between 1000 and 64000; and the checkpoints a run keeps are hidden git refs to blobs, never commits."""
import subprocess

import pytest


@pytest.fixture
def modules(request, monkeypatch):
    monkeypatch.syspath_prepend(str(request.config.rootpath / "scripts"))
    import checkpoints
    import conversation_store
    import handoff
    import runs
    return conversation_store, handoff, runs, checkpoints


def long(store, root, turns=30, chars=400):
    """A conversation of `turns` messages of `chars` characters each, the person's and the agent's in turn."""
    conversation, _ = store.start(root, "s")
    for n in range(turns):
        store.add(root, conversation, "agent" if n % 2 else "person", ("Message %02d " % (n + 1)).ljust(chars, "w"))
    return conversation


def test_a_handoff_holds_the_first_message_and_the_latest_turns_newest_first_within_its_budget(modules, tmp_path):
    store, handoff, _, _ = modules
    conversation = long(store, tmp_path)
    assert handoff.budget(tmp_path, conversation) == 16000
    assert handoff.of(tmp_path, conversation).references == []
    handoff.set_budget(tmp_path, conversation, 1000)
    found = handoff.of(tmp_path, conversation)
    kept = store.messages(tmp_path, conversation)
    assert (found.first.author, found.first.text) == kept[0]
    assert [t.number for t in found.turns] == list(range(22, 31))     # nine of 100 tokens after the first's 100
    assert all((t.author, t.text) == kept[t.number - 1] and t.status == "ended" for t in found.turns)
    assert found.references == list(range(2, 22))
    assert found.tokens() <= 1000


def test_a_handoff_always_holds_the_partial_work_of_an_interrupted_turn_and_every_key_outcome(modules, tmp_path):
    store, handoff, runs, _ = modules
    conversation = long(store, tmp_path, turns=31)
    handoff.set_budget(tmp_path, conversation, 1000)
    handoff.add_outcome(tmp_path, conversation, "The schema is settled")
    handoff.add_outcome(tmp_path, conversation, "The tests  run\non every push")
    run = runs.start(tmp_path, conversation).run
    runs.checkpoint(run, work="Half the migration is written")
    found = handoff.of(tmp_path, conversation, lost=run)
    assert found.outcomes == ["The schema is settled", "The tests run on every push"]
    assert found.partial == ["Half the migration is written"]
    assert found.turns[-1].number == 31 and found.turns[-1].status == "interrupted"
    assert handoff.of(tmp_path, conversation).partial == []      # no run lost, no turn interrupted
    assert found.tokens() <= 1000


def test_an_earlier_turn_whose_run_answered_a_later_message_is_not_interrupted(modules, tmp_path, monkeypatch):
    store, handoff, runs, _ = modules
    monkeypatch.setattr(runs.agent, "answer", lambda transcript: "Both are done")
    conversation, _ = store.start(tmp_path, "s")
    store.add(tmp_path, conversation, "person", "Message 1")
    run = runs.start(tmp_path, conversation).run
    runs.checkpoint(run, work="Half of message 1 is done")
    store.add(tmp_path, conversation, "person", "Message 2")
    runs.answer(run)
    runs.finish(run)
    found = runs.start(tmp_path, conversation).handoff
    assert found.first.status == "ended" and found.partial == []


def test_what_a_handoff_always_holds_is_clipped_to_a_share_of_the_budget_when_it_alone_overflows(modules, tmp_path):
    store, handoff, _, _ = modules
    conversation = long(store, tmp_path, turns=3, chars=8000)
    handoff.set_budget(tmp_path, conversation, 1000)
    handoff.add_outcome(tmp_path, conversation, "o" * 8000)
    found = handoff.of(tmp_path, conversation)
    assert found.first.text == store.messages(tmp_path, conversation)[0][1][:2000]
    assert found.outcomes == ["o" * 2000]
    assert 1 in found.references and found.tokens() <= 1000


@pytest.mark.parametrize("number", [999, 64001])
def test_a_budget_is_between_1000_and_64000_tokens(modules, tmp_path, number):
    store, handoff, _, _ = modules
    conversation, _ = store.start(tmp_path, "s")
    with pytest.raises(ValueError):
        handoff.set_budget(tmp_path, conversation, number)


def test_a_message_a_handoff_references_is_read_on_demand_and_no_other(modules, tmp_path):
    store, _, runs, _ = modules
    conversation = long(store, tmp_path, turns=4)
    run = runs.start(tmp_path, conversation).run
    assert runs.read(run, 2) == store.messages(tmp_path, conversation)[1]
    with pytest.raises(ValueError):
        runs.read(run, 5)


def test_a_checkpoint_is_a_hidden_ref_to_a_blob_and_moves_no_branch(modules, tmp_path):
    store, _, runs, checkpoints = modules
    conversation = long(store, tmp_path, turns=1)
    run = runs.start(tmp_path, conversation).run
    first = runs.checkpoint(run, work="begun")
    second = runs.checkpoint(run)
    assert store.branch(tmp_path, conversation) == "conversations/%s" % conversation
    assert [c.ref for c in checkpoints.on(tmp_path, first.branch)] == [first.ref, second.ref]
    assert first.ref.startswith("refs/checkpoints/conversations/%s/" % conversation)
    git = ["git", "-C", str(tmp_path)]
    assert subprocess.run(git + ["cat-file", "-t", first.ref], capture_output=True, text=True).stdout.strip() == "blob"
    assert subprocess.run(git + ["for-each-ref", "refs/heads/"], capture_output=True, text=True).stdout == ""
    assert checkpoints.on(tmp_path, "conversations/other") == []
