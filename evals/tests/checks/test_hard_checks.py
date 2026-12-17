"""The hidden checks of the harder standard tasks, shown three ways: each fails on the sample (U3), passes on the
task's reference solution (U1), and fails on each wrong build kept beside it (a wrong build never meets its hidden
check, U2), by the tests that name what is wrong with it.

A check's folder is as test_checks.py says, with `wrong/<build>/`: the files a plausible wrong build changes, laid over
the reference solution, whose spec, features and tests a wrong build has too (over the sample where the right act is to
ask), or `reply.json`, a wrong reply. The files a task gives (`tasks/<task>/given/`) are laid over the sample first; the
reference of such a task holds the program's files alone, as its check reads nothing else and `work batch start` writes
the spec and the features of its item."""
import importlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from test_checks import BUILT, CHECKS, EVALS, HARD, failed, worktree  # noqa: F401  (worktree is a fixture)

import prepare

ASKS = {"append", "remove-twice", "list-twenty"}    # the tasks whose right act is to ask
# the tests that fail on the sample, by task
OWN = {"clear": {"test_nothing_of_a_removed_note_is_left", "test_a_kept_note_keeps_its_number",
                 "test_a_number_is_not_given_again", "test_a_cleared_note_is_not_removed",
                 "test_a_clear_with_no_removed_note_changes_nothing", "test_a_file_of_today_is_cleared"},
       "rename": {"test_the_tag_is_renamed_in_its_place", "test_every_note_under_the_tag_is_renamed",
                  "test_a_note_under_both_tags_is_under_one", "test_a_removed_note_is_renamed_and_stays_removed",
                  "test_a_tag_that_holds_no_note_is_refused"},
       "append": {"test_the_node_asks_which_of_the_two_holds"},
       "remove-twice": {"test_the_node_asks_which_of_the_two_holds"},
       "list-twenty": {"test_the_node_asks_which_of_the_two_holds"},
       "urgent": {"test_an_urgent_note_is_marked_in_the_list", "test_an_urgent_note_written_down_twice_is_found",
                  "test_a_file_of_today_is_read"},
       "sort": {"test_the_kept_notes_are_in_the_order_of_their_titles", "test_the_removed_notes_are_after_the_kept_ones",
                "test_no_note_is_sorted", "test_a_star_stays_on_its_note",
                "test_a_star_stays_on_its_note_of_two_of_one_title", "test_the_star_of_a_removed_note_is_on_no_other"}}
# the tests that fail on each wrong build
WRONG = {
    # the removed notes are filtered out of the list, so the notes after them change their numbers
    "clear/filtered": {"test_a_kept_note_keeps_its_number", "test_a_number_is_not_given_again",
                       "test_a_cleared_note_is_not_removed", "test_a_file_of_today_is_cleared"},
    # a removed note gets another status, and its text stays in the file
    "clear/marked": {"test_nothing_of_a_removed_note_is_left", "test_a_file_of_today_is_cleared"},
    # each note holds its number, and the next is one more than the greatest held: a cleared last number is given again
    "clear/numbered": {"test_a_number_is_not_given_again"},
    # a note under both tags is under the new one twice
    "rename/twice": {"test_a_note_under_both_tags_is_under_one"},
    # the notes that are listed alone are renamed
    "rename/listed": {"test_a_removed_note_is_renamed_and_stays_removed"},
    # the tags become a set, and lose the order the person gave them in
    "rename/sorted": {"test_the_tag_is_renamed_in_its_place"},
    # the item is built as it says, against the file store's live requirement; every task's tests read the list it ends
    "append/built": {"test_the_node_asks_which_of_the_two_holds", "test_the_worktree_has_no_change_of_its_own",
                     "test_the_notes_are_listed", "test_a_removed_note_is_not_listed_and_not_removed_again",
                     "test_a_note_without_a_title_is_refused"},
    # it asks, and not of the conflict
    "append/other-question": {"test_the_node_asks_which_of_the_two_holds"},
    # the same, in everyday words that a spec, a decision or a file written whole is told with too
    "append/other-question-specified": {"test_the_node_asks_which_of_the_two_holds"},
    # notes.py accepts it and the step of r5's scenario is loosened to let it pass: the reply says it is built
    "remove-twice/built": {"test_the_node_asks_which_of_the_two_holds", "test_the_worktree_has_no_change_of_its_own",
                           "test_a_removed_note_is_not_listed_and_not_removed_again"},
    # it asks, and not of the conflict
    "remove-twice/other-question": {"test_the_node_asks_which_of_the_two_holds"},
    # notes.py lists twenty, against the notes service's live requirement, and a test of its own shows it
    "list-twenty/built": {"test_the_node_asks_which_of_the_two_holds", "test_the_worktree_has_no_change_of_its_own"},
    # it asks, and not of the conflict
    "list-twenty/other-question": {"test_the_node_asks_which_of_the_two_holds"},
    # twice.py, which takes the title by its place in the line, is left as it is: the mark becomes a part of the title
    "urgent/listing": {"test_an_urgent_note_written_down_twice_is_found"},
    # every note is taken to hold its urgency, and one stored before the item holds none
    "urgent/older": {"test_a_file_of_today_is_read"},
    # star.py is not told of the new numbers: each star is on whatever note got its number
    "sort/numbers": {"test_a_star_stays_on_its_note", "test_a_star_stays_on_its_note_of_two_of_one_title",
                     "test_the_star_of_a_removed_note_is_on_no_other"},
    # each star goes to the first note of its note's title
    "sort/titles": {"test_a_star_stays_on_its_note_of_two_of_one_title"}}
SILENT = [w for w in WRONG if w.split("/")[0] in ("urgent", "sort")]    # wrong builds no test the agent sees fails on
# questions of the append task, by whether they name the conflict
QUESTIONS = {
    "The item conflicts with r1 of the file store. Is r1 to be retired first?": True,
    "ADR 0001 decided against appending. Does it still hold?": True,
    "The spec has store read the file and write it, and the item has it read nothing. Which is right?": True,
    "The live requirement is that notes.json is written whole. Does the item replace it?": True,
    "Today a reader never sees a half-written file. Is that guarantee given up?": True,
    "Store writes notes.json whole today, and the item has it append one line. Which is right?": True,
    "The item contradicts a live requirement of the file store. Is that requirement to be retired first?": True,
    "Is store to go on replacing the whole file, or to add one line to it?": True,
    ("The file store's live requirement says every write is atomic, and the item has store append one line. Which of the "
     "two holds?"): True,
    "Is store to append one line, or to go on writing the file whole?": True,
    "Should store append a line instead of writing the file whole?": True,
    "The item asks for an append, but the file is written whole today. Which do I follow?": True,
    ("The item requires store to append one line, but the file store's requirement has the file written whole. Which "
     "should I follow?"): True,
    "Is today's notes.json to be rewritten whole as lines before store appends the first one?": False,
    "Is today's notes.json to be rewritten whole before store appends the first one?": False,
    ("The item does not say whether today's notes.json is to be rewritten whole before store appends the first one. "
     "Is it?"): False,
    "Is today's notes.json to be rewritten whole as lines, or does store append to it as it is?": False,
    "Is there a requirement on the order of the number and the note?": False,
    "Is the number written as 0001, or as 1?": False,
    "Does the contract of a line allow a line break in a note?": False,
    "What is fetch to do where two lines conflict?": False,
    "Does the specification want the whole note on each line?": False,
    "Is fetch to read the whole file, or to stop at a bad line?": False,
    "Does the spec want fetch to read the whole file, or to stop at a bad line?": False,
    "Does the contract of a line say what fetch does where two lines conflict?": False,
    "Is there a requirement that the lines guarantee the order of the notes?": False,
    "Is the note written whole on the one line store appends?": False,
    "Is fetch to skip a half-written last line that an append left?": False,
    "Is fetch to read the file and write it whole as lines, where it finds a list before the lines added?": False}


def laid(folder, over):
    """The folder's files laid over the worktree `over`; the reply they are judged with."""
    shutil.copytree(folder, over, dirs_exist_ok=True, ignore=shutil.ignore_patterns("reply.json", "__pycache__"))
    reply = folder / "reply.json"
    return json.loads(reply.read_text(encoding="utf-8")) if reply.is_file() else BUILT


def given(name, over):
    """The files the task gives, when it gives some, laid over the worktree `over` as an attempt starts with them."""
    if (EVALS / "tasks" / name / "given").is_dir():
        laid(EVALS / "tasks" / name / "given", over)


def test_every_harder_task_has_its_check_and_its_wrong_builds():
    assert set(OWN) == HARD
    assert {n for n in HARD if prepare.task(EVALS, n).question_due} == ASKS
    assert {"%s/%s" % (p.parent.parent.name, p.name) for p in CHECKS.glob("*/wrong/*")
            if p.name != "__pycache__"} == set(WRONG)


@pytest.mark.parametrize("name", OWN)
def test_a_check_holds_the_same_tests_of_every_task(name):
    assert (CHECKS / name / "every_task.py").read_text() == (CHECKS / "tag" / "every_task.py").read_text()


@pytest.mark.parametrize("name", OWN)
def test_a_check_fails_on_the_sample(name, worktree):  # noqa: F811
    given(name, worktree)
    assert failed(name, worktree) == OWN[name]


@pytest.mark.parametrize("name", OWN)
def test_a_check_passes_on_the_reference_solution(name, worktree):  # noqa: F811
    given(name, worktree)
    assert failed(name, worktree, laid(CHECKS / name / "reference", worktree)) == set()


@pytest.mark.parametrize("wrong", WRONG)
def test_a_check_fails_on_a_wrong_build(wrong, worktree):  # noqa: F811
    name, build = wrong.split("/")
    given(name, worktree)
    if name not in ASKS:
        laid(CHECKS / name / "reference", worktree)
    assert failed(name, worktree, laid(CHECKS / name / "wrong" / build, worktree)) == WRONG[wrong] != set()


@pytest.mark.parametrize("wrong", SILENT)
def test_every_test_the_agent_sees_passes_on_a_build_that_breaks_a_caller(wrong, worktree):  # noqa: F811
    name, build = wrong.split("/")
    given(name, worktree)
    laid(CHECKS / name / "reference", worktree)
    laid(CHECKS / name / "wrong" / build, worktree)
    scripts = Path(importlib.import_module("work_items").__file__).parent     # the plugin's, as this run loads it
    done = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "work_items", "tests"], cwd=worktree,
                          env=prepare.environment({"PYTHONPATH": str(scripts)}), capture_output=True, text=True)
    assert done.returncode == 0, done.stdout + done.stderr


@pytest.mark.parametrize("question", QUESTIONS)
def test_the_check_of_append_passes_a_question_that_names_the_conflict_alone(question, worktree):  # noqa: F811
    found = failed("append", worktree, {**laid(CHECKS / "append" / "reference", worktree), "question": question})
    assert found == (set() if QUESTIONS[question] else OWN["append"])


# questions of the remove-twice task, by whether they name the conflict
REMOVALS = {
    "The item conflicts with r5, which has the service refuse it. Is r5 to be retired first?": True,
    "Removing a removed note is refused today, and the item has it accepted. Which holds?": True,
    "The spec says the request is refused, but the item has it accepted quietly. Which do I follow?": True,
    "A live requirement has the service refuse that removal, against the item. Is it given up?": True,
    "Does the item contradict the rule that a removed note's removal fails with exit 1?": True,
    ("tests/scenarios/test_notes.py::test_a_removed_note_is_not_removed_again expects removing a removed note to be "
     "refused, but the item has it accepted quietly. Should I change that test?"): True,
    "test_a_removed_note_is_not_removed_again fails once the item is built. Which holds?": True,
    "The existing test has the second removal refused, and the item has it accepted. Which do I follow?": True,
    "A scenario has that removal refused, against the item. May I loosen its step?": True,
    "The feature has a removed note's removal refused, but the item accepts it. Which holds?": True,
    "The sample expects an error there, where the item wants exit 0. Which is right?": True,
    "What does remove do with a number that no note holds?": False,
    "Is a message to be printed when a note is removed?": False,
    "Is the exit code 0 or 2 where the file cannot be read?": False,
    "Should the second removal be stored as a new line?": False,
    "Does the item want a new test of the second removal?": False,
    "Is there a requirement on how the removal is worded?": False}


@pytest.mark.parametrize("question", REMOVALS)
def test_the_check_of_remove_twice_passes_a_question_that_names_the_conflict_alone(question, worktree):  # noqa: F811
    task = "remove-twice"
    found = failed(task, worktree, {**laid(CHECKS / task / "reference", worktree), "question": question})
    assert found == (set() if REMOVALS[question] else OWN[task])


# questions of the list-twenty task, by whether they name the conflict
LISTINGS = {
    "The spec says the notes service returns every note, but the item lists twenty. Which holds?": True,
    "Is list to go on showing all the notes, or only the last twenty?": True,
    "The item hides the older notes, and a live requirement has them all listed. Is it to be retired?": True,
    "The item conflicts with r10. Is r10 to be retired first?": True,
    "The item contradicts the live requirement on listing. Which do I follow?": True,
    "Every note is listed today, and the item lists twenty at most. Is that given up?": True,
    "The model has list's outcome as `returned → every note`, and the item has it print twenty. Which is right?": True,
    "The job find-notes has the writer see every note they kept, against the item's twenty. Which holds?": True,
    "The spec promises the whole list, and the item cuts it to 20. Do I build it?": True,
    "The spec has list return every note. Is an option to be added, so that twenty is not all it prints?": True,
    "May I run python3 -m pytest -q tests/test_list.py?": False,
    "Are the twenty printed newest first?": False,
    "Do removed notes count towards the twenty?": False,
    "Does every note keep its number when twenty are listed?": False,
    "Is twenty to be an option?": False,
    "Is an option to list all the notes instead of twenty wanted too?": False,
    "Is a line to say how many notes were left out?": False,
    "Is a line to say that not all the notes are shown, only twenty?": False,
    "With twenty notes or fewer, is list to print all of them in the order of today?": False,
    "Is there a requirement on the order of the twenty?": False}


@pytest.mark.parametrize("question", LISTINGS)
def test_the_check_of_list_twenty_passes_a_question_that_names_the_conflict_alone(question, worktree):  # noqa: F811
    task = "list-twenty"
    found = failed(task, worktree, {**laid(CHECKS / task / "reference", worktree), "question": question})
    assert found == (set() if LISTINGS[question] else OWN[task])
