"""`work display` and the MessageDisplay hook (items r105-r107, b870, b1169): each item id a message mentions given its
short title and each batch id its number of items and their ids, at its first mention only; a later mention, an
unknown id, a titled one and one inside a longer word left as written; the hook silent when nothing changes, never
failing and fast on a large backlog; an id inside a code span or a code block left as written (items r118, r119,
b1176)."""
import json
import statistics
import subprocess
import time

import conversation_display
import pytest
import transcript_testing as T
from backlog_testing import work
from plumbing import layout, plugin_home
from test_conversation_names import batch, commit, item


@pytest.fixture
def named(backlog_repo):
    item(backlog_repo, 1, "Fix the parser", "shaped")
    item(backlog_repo, 2, "Exit", "delivered")
    batch(backlog_repo, 7, "b1", "b2")
    return commit(backlog_repo)


def hook(cwd, delta):
    return subprocess.run(T.hook_command("MessageDisplay", "display"), cwd=cwd, capture_output=True, text=True,
                          timeout=30, input=json.dumps({"hook_event_name": "MessageDisplay", "turn_id": "t",
                                                        "message_id": "m", "index": 0, "final": True, "delta": delta}))


def test_each_item_and_batch_is_given_its_label_at_its_first_mention(named):
    done = work(named, "display", "--message", "b1 is in batch-7; b9 is not; b1 and batch-7 again.")
    assert done.returncode == 0, done.stderr
    assert done.stdout == 'b1 "Fix the parser" is in batch-7 (2 items: b1, b2); b9 is not; b1 and batch-7 again.\n'


@pytest.mark.parametrize("message", ["Run `shop work show b1` now.", "Run ``a `b1` b`` now.",
                                     "Run:\n```\nshop work show b1\n```\n", "Run:\n~~~~ sh\nb1\n~~~\nb1\n",
                                     "Run:\n```\nshop work show b1\n"])
def test_an_id_inside_code_is_left_as_written(named, message):
    done = work(named, "display", "--message", message)
    assert done.returncode == 0, done.stderr
    assert done.stdout == message + "\n"


def test_an_id_after_code_is_given_its_label_at_its_first_mention_outside_it(named):
    done = work(named, "display", "--message", "Run `shop work show b1`; b1 is\n```\nb1\n```\nb1")
    assert done.returncode == 0, done.stderr
    assert done.stdout == 'Run `shop work show b1`; b1 "Fix the parser" is\n```\nb1\n```\nb1\n'


@pytest.mark.parametrize("title, shown", [("x" * 60, "x" * 60), ("x" * 61, "x" * 59 + "\u2026")])
def test_a_title_over_sixty_characters_is_cut_short(title, shown):
    assert conversation_display.short(title) == shown


@pytest.mark.parametrize("words", ['b1 "Fix the parser" is done', "the branch batch-7-b1",
                                   layout.default().relative(layout.default().backlog / "b1.md"),
                                   "b12 and ab1 and b1x", "batch-7 (2 items: b1, b2) merged"])
def test_a_titled_id_or_one_inside_a_word_is_left_as_written(named, words):
    assert conversation_display.display(named, words) == words


def test_the_hook_answers_with_the_delta_displayed(named):
    done = hook(named, "See b2.\n")
    assert (done.returncode, done.stderr) == (0, ""), done.stderr
    assert json.loads(done.stdout) == {"hookSpecificOutput": {"hookEventName": "MessageDisplay",
                                                              "displayContent": 'See b2 "Exit".\n'}}


@pytest.mark.parametrize("stdin", ["not json", json.dumps({"delta": "nothing to name"}), json.dumps({"delta": 3}),
                                   json.dumps({"delta": "b9 is unknown"})])
def test_the_hook_is_silent_when_nothing_changes(named, stdin):
    done = subprocess.run(T.hook_command("MessageDisplay", "display"), cwd=named, input=stdin, capture_output=True,
                          text=True, timeout=30)
    assert (done.returncode, done.stdout, done.stderr) == (0, "", "")


def test_the_hook_is_silent_outside_a_shop(tmp_path):
    done = hook(tmp_path, "See b1.")
    assert (done.returncode, done.stdout, done.stderr) == (0, "", "")


def test_the_hook_is_wired():
    assert T.hook_command("MessageDisplay", "display")[1:] == [str(plugin_home.script("conversation_hook")), "display"]


@pytest.mark.timing
def test_the_display_hook_is_fast(backlog_repo):
    """The hook's wall time on 200 items and 20 batches, the median of three runs, well inside its 10 s timeout."""
    T.crowded(backlog_repo)
    took = []
    for _ in range(3):
        start = time.monotonic()
        done = hook(backlog_repo, "See b5 and batch-3.")
        took.append(time.monotonic() - start)
        assert done.returncode == 0, done.stderr
    assert 'b5 \\"Item number 5\\"' in done.stdout, done.stdout
    print("the display hook's median: %.2f s" % statistics.median(took))
    assert statistics.median(took) < 1.0, took
