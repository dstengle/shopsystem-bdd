"""`work display` and the MessageDisplay hook (items r105, r106, r248-r252, b870, b1169, i1895): each item id a message mentions given its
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
from backlog_testing import git, work
from plumbing import layout, plugin_home, shop_layout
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


@pytest.fixture
def shop(backlog_repo):
    """A shop folder of two contexts, `own` its record, each with a batch-7 of its own items; batch-8 is messaging's."""
    top = backlog_repo / "shop"
    for name, n in (("own", 1), ("messaging", 3)):
        index = layout.default(top / name).index
        index.parent.mkdir(parents=True)
        index.write_text("---\nid: bounded-context/ex.com/prod/%s\n---\n# %s\n" % (name, name))
        item(top / name, n, "Item of %s" % name, "shaped")
        batch(top / name, 7, "b%d" % n)
    batch(top / "messaging", 8, "b3")
    shop_layout.file(top).write_text(shop_layout.render({"own": "own", "messaging": "messaging"}, record="own"))
    git(top, "init", "-q", "-b", "main")
    return top


@pytest.mark.parametrize("message, shown", [
    ("messaging/batch-7 merged", "messaging/batch-7 (1 item: b3) merged"),
    ("messaging's batch-7 merged", "messaging's batch-7 (1 item: b3) merged"),
    ("messaging\u2019s **batch-7** merged", "messaging\u2019s **batch-7 (1 item: b3)** merged"),
    ("batch-7, messaging's batch-7, own/batch-7 and messaging/batch-7",
     "batch-7 (1 item: b1), messaging's batch-7 (1 item: b3), own/batch-7 and messaging/batch-7"),
    ("batch-8, own's batch-8 and other/batch-7", None),
    ("other's batch-7 merged", "other's batch-7 (1 item: b1) merged"),
    ("It's batch-7 that waits", "It's batch-7 (1 item: b1) that waits"),
    ("today\u2019s batch-7 and messaging's batch-7",
     "today\u2019s batch-7 (1 item: b1) and messaging's batch-7 (1 item: b3)"),
    ("the 'messaging' batch-7", "the 'messaging' batch-7 (1 item: b3)"),
    ("the branch messaging/batch-7-b3 and the path messaging/batch-7/plan", None),
    ("messaging/batch-7 (1 item: b3)", None), ("`messaging/batch-7`", None)])
def test_a_batch_is_given_the_items_of_the_context_its_mention_speaks_of(shop, message, shown):
    assert conversation_display.display(shop / "own", message) == (shown or message)


@pytest.mark.parametrize("before", ["It's", "today\u2019s", "the person's", "the 'shopfloor'"])
def test_a_word_with_an_apostrophe_is_no_context_name_where_there_is_no_shop_file(named, before):
    assert conversation_display.display(named, before + " batch-7") == before + " batch-7 (2 items: b1, b2)"


def test_a_word_that_is_no_context_name_leaves_a_batch_in_a_shop_folder_as_written(shop):
    assert conversation_display.display(shop, "It's batch-7") == "It's batch-7"


def test_the_hook_displays_for_the_context_the_session_works_in(shop):
    def displayed(cwd):
        return json.loads(hook(cwd, "b3, batch-7, own's batch-7").stdout)["hookSpecificOutput"]["displayContent"]
    assert displayed(shop / "messaging") == 'b3 "Item of messaging", batch-7 (1 item: b3), own\'s batch-7 (1 item: b1)'
    assert displayed(shop) == "b3, batch-7, own's batch-7 (1 item: b1)"


def test_a_shop_folder_of_no_record_context_names_only_a_batch_with_a_context_name(shop):
    shop_layout.file(shop).write_text(shop_layout.render({"own": "own", "messaging": "messaging"}))
    assert conversation_display.display(shop, "b1, batch-7, own/batch-7") == "b1, batch-7, own/batch-7 (1 item: b1)"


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
