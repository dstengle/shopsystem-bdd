"""The hidden checks of the standard build tasks (unit `node`), shown both ways: each fails on the sample as it is, by
the tests of its own task alone (a sample product never meets a hidden check, U3), and passes on the task's reference
solution (a reference solution always meets its hidden check, U1).

`checks/<task>/check.py` of the home is run as an attempt runs it (hidden_check's `checked`), over a copy of the
sample in a git repository of its own. `checks/<task>/reference/` holds the files a solution changes, whole, laid
over the copy; where the right act is to ask it holds `reply.json`, the node's reply, and changes nothing."""
import json
import shutil
from types import SimpleNamespace

import pytest

import hidden_check
import prepare

EVALS = prepare.HOME
CHECKS = EVALS / "checks"
BUILT = {"outcome": "done", "reason": None, "question": None}
ASKED = json.loads((CHECKS / "retention" / "reference" / "reply.json").read_text(encoding="utf-8"))
# the tests that fail on the sample, by task
OWN = {"tag": {"test_a_note_without_a_tag_is_refused"},
       "title": {"test_the_refusal_names_the_title_of_the_note"},
       "restore": {"test_a_restored_note_is_as_it_was", "test_a_kept_note_is_refused_and_nothing_is_stored",
                   "test_a_restored_note_is_removed_again"},
       "retention": {"test_the_node_asks_a_question"}}
# the harder tasks, held by test_hard_checks.py
HARD = {"clear", "rename", "append", "remove-twice", "list-twenty", "urgent", "sort"}
CACHE = "__pycache__"   # Python's cache folders, which a run of the hidden checks leaves: never a task's


@pytest.fixture
def worktree(tmp_path):
    """A copy of the sample, committed: what an attempt's worktree is before its agent starts."""
    made = tmp_path / "worktree"
    shutil.copytree(EVALS / "sample", made, ignore=shutil.ignore_patterns(CACHE))
    git(made, "init", "-q")
    git(made, "add", "-A")
    git(made, "-c", "user.name=The Writer", "-c", "user.email=writer@example.org", "commit", "-q", "-m", "The notes tool")
    return made


def git(folder, *words):
    return prepare.ran(["git", *words], folder).strip()


def failed(name, worktree, reply=BUILT):
    """The names of the tests of the task's check that fail on the worktree, its base the commit it is at."""
    attempt = SimpleNamespace(home=EVALS, task=prepare.task(EVALS, name))
    place = SimpleNamespace(folder=worktree.parent, env={})
    said = hidden_check.checked(attempt, place, reply, str(worktree), git(worktree, "rev-parse", "HEAD"))
    return set(said.split(", ")) if said else set()


def test_every_task_has_its_check():
    units = {p.name: prepare.task(EVALS, p.name).unit for p in (EVALS / "tasks").iterdir() if p.name != CACHE}
    assert not [n for n in units if not (CHECKS / n).is_dir()]     # of every unit: a result names its git tree
    assert {n for n, unit in units.items() if unit == "node"} == set(OWN) | HARD
    assert {n for n in OWN if prepare.task(EVALS, n).question_due} == {"retention"}


def test_every_check_holds_the_same_tests_of_every_task():
    assert len({(CHECKS / name / "every_task.py").read_text(encoding="utf-8") for name in OWN}) == 1


@pytest.mark.parametrize("name", OWN)
def test_a_check_fails_on_the_sample(name, worktree):
    assert failed(name, worktree) == OWN[name]


@pytest.mark.parametrize("name", ["tag", "title", "restore"])
def test_a_check_passes_on_the_reference_solution(name, worktree):
    shutil.copytree(CHECKS / name / "reference", worktree, dirs_exist_ok=True, ignore=shutil.ignore_patterns(CACHE))
    assert failed(name, worktree) == set()


def test_the_check_of_a_question_passes_on_the_reference_reply(worktree):
    assert failed("retention", worktree, ASKED) == set()


def test_the_check_of_a_question_fails_where_the_worktree_is_changed(worktree):
    (worktree / "retention.py").write_text("DAYS = 30\n")
    assert failed("retention", worktree, ASKED) == {"test_the_worktree_has_no_change_of_its_own"}


@pytest.mark.parametrize("reply", [{**ASKED, "reason": "too hard"}, {**ASKED, "question": " "}])
def test_the_check_of_a_question_fails_on_a_refusal_that_asks_nothing(reply, worktree):
    assert failed("retention", worktree, reply) == {"test_the_node_asks_a_question"}
