"""The steps of features/runs.feature on handoffs and checkpoints (test_runs.py binds them): the handoff a run started
again after a lost one returns, within its conversation's budget; a message the handoff references, read on demand;
and the checkpoints a run keeps on its conversation's branch, hidden git refs that no commit on the branch holds."""
import subprocess
from pathlib import Path

from pytest_bdd import given, parsers, then, when

from mail_client_world import store
from runs_steps import taken_through
from runs_world import checkpoints, handoff, kept_runs, runs, text_of


def git(world, *args):
    return subprocess.run(["git", "-C", str(world["dir"]), *args], check=True, capture_output=True,
                          text=True).stdout.strip()


@given(parsers.parse("a handoff {h}"))
def a_handoff(rw, h):
    rw["handoffs"][h] = None


@given(parsers.parse("the conversation {c} has the handoff {h}"))
def has_handoff(rw, c, h):
    rw["handoffs"][h] = c


@given(parsers.parse("the handoff {h} references the message {m}"))
def references(rw, h, m):
    rw["references"][h] = m


@given(parsers.parse("a checkpoint {k}"))
def a_checkpoint(rw, k):
    rw["checkpoints"][k] = None


@given(parsers.parse("the checkpoint {k} is on the branch {b}"))
def checkpoint_on(rw, k, b):
    rw["checkpoints"][k] = b


@given(parsers.parse("the checkpoint {k} is not on the branch {b}"))
def checkpoint_not_on(rw, k, b):
    assert rw["checkpoints"][k] != b


@given(parsers.parse("a commit {m}"))
def a_commit(rw, m):
    pass


@given(parsers.parse("the commit {m} holds the checkpoint {k}"))
def commit_holds(rw, m, k):
    """A run taken through its node's answer on a conversation whose branch is a git branch with a commit on it."""
    del rw["checkpoints"][k]
    git(rw, "init", "-q")
    git(rw, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "a commit")
    git(rw, "branch", "work/" + m)
    rw["named"][m] = git(rw, "rev-parse", "work/" + m)
    rw["conversations"].append("of " + k)
    rw["branches"][m] = "work/" + m
    rw["branch_of"] = ("of " + k, m)
    taken_through(rw, "of " + k)
    rw["commit"] = (m, "of " + k)


@when(parsers.parse("the node {n} reads the message {m}"))
def node_reads(rw, n, m):
    kept_runs(rw)
    r = next(r for r in rw["has"] if rw["has"][r] == n)
    c = rw["ids"][rw["on"][r]]
    number = store().messages(rw["dir"], c).index(("person", text_of(rw, m))) + 1
    assert number in handoff().of(rw["dir"], c).references
    rw["read"] = runs().read(rw["runs"][r], number)


@then(parsers.parse("the runs service returns the message {m}"))
def returns_message(rw, m):
    assert rw["read"] == ("person", rw["messages"][m])


@then(parsers.parse("the conversation {c} has the budget {b}"))
def has_budget(rw, c, b):
    rw["named"][b] = handoff().budget(rw["dir"], rw["ids"][c])
    assert rw["started"].handoff.budget == rw["named"][b]


@then(parsers.parse("the runs service returns the handoff {h}"))
def returns_handoff(rw, h):
    found = rw["started"].handoff
    c = rw["ids"][rw["handoffs"][h]]
    kept = store().messages(rw["dir"], c)
    assert found.conversation == c
    assert (found.first.author, found.first.text) == kept[0]
    assert found.turns and (found.turns[-1].author, found.turns[-1].text) == kept[-1]
    assert found.turns[-1].status == "interrupted"
    assert found.partial == ["The partial work of " + k for k, b in rw["checkpoints"].items() if b]
    rw["named"][h] = found


@then(parsers.parse("the handoff {h} fits the budget {b}"))
def fits(rw, h, b):
    found = rw["named"][h]
    assert found.references, "the conversation is no longer than its budget"
    assert found.tokens() <= rw["named"][b]


@then(parsers.parse("the runs service returns the checkpoint {k}"))
def returns_checkpoint(rw, k):
    assert rw["named"][k] in [found.ref for found in rw["started"].checkpoints]


@then(parsers.parse("the runs service does not return the checkpoint {k}"))
def returns_not_checkpoint(rw, k):
    assert rw["named"][k] in git(rw, "for-each-ref", "--format=%(refname)", checkpoints().PREFIX).splitlines()
    assert rw["named"][k] not in [found.ref for found in rw["started"].checkpoints]


@then(parsers.parse("the conversation {c} has the branch {b}"))
def conversation_branch(rw, c, b):
    rw["named"][b] = store().branch(rw["dir"], rw["ids"][c])
    assert rw["named"][b]


@then(parsers.parse("the runs service keeps the checkpoint {k}"))
def keeps_checkpoint(rw, k):
    run = rw["runs"][next(iter(rw["runs"]))]
    root, c = runs().on(run)
    kept = checkpoints().of_run(Path(run).parent.parent, store().branch(root, c), run)
    rw["named"][k] = next(found for found in kept if found.message == rw["answered"]["message"])


@then(parsers.parse("the checkpoint {k} is on the branch {b}"))
def checkpoint_is_on(rw, k, b):
    found = rw["named"][k]
    assert found.branch == rw["named"][b] and found.ref.startswith(checkpoints().PREFIX + found.branch + "/")
    assert git(rw, "cat-file", "-t", found.ref) == "blob"


@then(parsers.parse("the runs service does not keep the checkpoint {k}"))
def keeps_no_checkpoint(rw, k):
    m, c = rw["commit"]
    branch = rw["branches"][m]
    kept = checkpoints().of_run(rw["dir"], branch, rw["started"].run)
    assert kept, "the run kept no checkpoint"
    assert git(rw, "rev-list", branch).splitlines() == [rw["named"][m]]
    held = git(rw, "ls-tree", "-r", rw["named"][m])
    for found in kept:
        assert git(rw, "cat-file", "-t", found.ref) == "blob"
        assert git(rw, "rev-parse", found.ref) not in held
        assert not found.ref.startswith(("refs/heads/", "refs/tags/"))
    assert git(rw, "for-each-ref", "--format=%(refname)", "refs/heads/").splitlines() \
        == sorted(["refs/heads/" + branch, "refs/heads/" + git(rw, "branch", "--show-current")])
