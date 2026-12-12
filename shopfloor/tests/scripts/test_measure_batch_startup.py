"""A batch's start-up, digressions and review waits (b1003, measurement r14): only the starting session's work up to
its dispatch of the driver is the batch's, every other main session's work in the window is a digression, as is a
subagent whose description does not name the batch (b1156, r15), and a review's wait runs from its reviewer's last
request to the commit of its record, its reviewer found by its dispatch, else among the review node runs of the run log
(i1474)."""
import datetime
import os
import subprocess

import measure_batch_graph
import measure_batch_read
import measure_batch_show
import measure_batch_startup as S
from measure_batch_testing import FIGURES
from plumbing import layout

T0 = datetime.datetime(2026, 11, 5, 10, 0, tzinfo=datetime.UTC)
WINDOW = (T0, T0 + datetime.timedelta(hours=1))
DRIVER = {"d": ("general-purpose", "batch-1 driver"), "r": ("shopsystem-bdd:pr-reviewer", "batch-1 review 1")}


def at(seconds, session="start", agent=None):
    return measure_batch_read.Request("q-%s-%s-%d" % (session, agent, seconds), session, agent,
                                      T0 + datetime.timedelta(seconds=seconds), "claude-opus-5-5", 1, 0, 0, 0, 1)


def keys(requests):
    return sorted(r.key for r in requests)


def test_the_starting_session_counts_only_until_it_dispatches_the_driver():
    before, start_up, driver = at(-30), [at(10), at(20)], at(30, agent="d")
    after, other = at(40), at(15, session="other")
    ours, digressions, session = S.split([before, *start_up, driver, after, other], DRIVER, "batch-1", WINDOW)
    assert session == "start"
    assert keys(digressions) == keys([after, other])
    assert keys(ours) == keys([before, *start_up, driver])


def test_with_no_driver_the_starting_session_counts_to_the_end_of_the_window():
    """The starting session is the one with the last request at or before the start."""
    earlier, starter, other = at(-90, session="old"), at(-10), at(15, session="old")
    later = at(3000)
    ours, digressions, session = S.split([earlier, starter, other, later], {}, "batch-1", WINDOW)
    assert session == "start" and keys(digressions) == keys([other]) and keys(ours) == keys([earlier, starter, later])


def test_another_batchs_driver_does_not_make_its_session_the_starting_one():
    types = {"x": ("general-purpose", "batch-2 driver")}
    _ours, digressions, session = S.split([at(-5), at(-4, session="else", agent="x"), at(6, session="else")], types,
                                          "batch-1", WINDOW)
    assert session == "start" and [r.session for r in digressions] == ["else"]


def test_a_subagent_whose_description_does_not_name_the_batch_is_a_digression():
    """b1156: another work's dispatch in the window, whole, is a digression; the batch's own, one with no description
    and one started before the window are not."""
    types = {**DRIVER, "o": ("general-purpose", "review the backlog"), "t": ("general-purpose", "batch-1 t1 b5"),
             "n": ("general-purpose", None), "e": ("general-purpose", "shape an item"),
             "b": ("general-purpose", "batch-10 t1 b5")}
    other, ours_too = [at(40, agent="o"), at(4000, agent="o"), at(50, agent="b")], [at(41, agent="t"), at(42, agent="n")]
    early = [at(-60, agent="e"), at(45, agent="e")]
    ours, digressions, _ = S.split([at(10), at(30, agent="d"), *other, *ours_too, *early], types, "batch-1", WINDOW)
    assert keys(digressions) == keys(other) and keys(ours) == keys([at(10), at(30, agent="d"), *ours_too, *early])


def test_the_start_up_with_no_request_is_zero():
    found = S.start_up([], "start")
    assert found["requests"] == 0 and found["cost"] == 0


def _git(root, *args, when=None):
    env = dict(os.environ, GIT_COMMITTER_DATE=when) if when else None
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, env=env)


def test_a_review_waits_from_its_reviewers_last_request_to_its_record(tmp_path):
    _git(tmp_path, "init", "-q", "-b", "main")
    _git(tmp_path, "config", "user.email", "a@b.c")
    _git(tmp_path, "config", "user.name", "a")
    record = tmp_path / ".shop" / "batches" / "1" / "review-1.md"
    record.parent.mkdir(parents=True)
    record.write_text("review\n")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-q", "-m", "work batch reviewed", when=(T0 + datetime.timedelta(seconds=600)).isoformat())

    class Review:
        number = 1

    class Unreviewed:
        number = 2
    waits = S.review_waits(tmp_path, "batch-1", [Review, Unreviewed],
                           [at(500, agent="r"), at(560, agent="r"), at(590, agent="z")], DRIVER)
    assert [(w["review"], w["seconds"]) for w in waits] == [(1, 40), (2, None)]
    assert waits[0]["duration"]


class Reviewed:
    def __init__(self, number):
        self.number = number


def recorded(root, *seconds):
    """A repository with the record of each review, review k committed at the k-th of `seconds` after T0."""
    _git(root, "init", "-q", "-b", "main")
    _git(root, "config", "user.email", "a@b.c")
    _git(root, "config", "user.name", "a")
    folder = layout.located(root).batches / "1"
    folder.mkdir(parents=True)
    for k, after in enumerate(seconds, 1):
        (folder / ("review-%d.md" % k)).write_text("review %d\n" % k)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "reviewed", when=(T0 + datetime.timedelta(seconds=after)).isoformat())
    return [Reviewed(k) for k in range(1, len(seconds) + 1)]


def review_runs(*sessions):
    return measure_batch_graph.Runs([{"operation": "reviews.review", "session": s, "start": T0.isoformat()}
                                     for s in sessions])


def waited(root, reviews, requests, types, runs):
    return [w["seconds"] for w in S.review_waits(root, "batch-1", reviews, requests, types, runs)]


def test_a_review_the_workflow_ran_after_the_graph_waits_from_its_dispatch(tmp_path):
    types = {"r2": ("shopsystem-bdd:pr-reviewer", "batch-1 review 2")}
    requests = [at(560, session="s1"), at(1170, agent="r2")]
    assert waited(tmp_path, recorded(tmp_path, 600, 1200), requests, types, review_runs("s1")) == [40, 30]


def test_a_review_the_graph_ran_after_the_workflow_waits_from_its_own_node_run(tmp_path):
    requests = [at(560, agent="r"), at(1170, session="s2")]
    assert waited(tmp_path, recorded(tmp_path, 600, 1200), requests, DRIVER, review_runs("s2")) == [40, 30]


def test_a_review_run_again_waits_from_the_node_run_that_made_its_record(tmp_path):
    requests = [at(300, session="broken"), at(560, session="again"), at(1170, session="s2")]
    runs = review_runs("broken", "again", "s2")
    assert waited(tmp_path, recorded(tmp_path, 600, 1200), requests, {}, runs) == [40, 30]


def test_a_review_with_no_node_run_before_its_record_has_no_wait(tmp_path):
    assert waited(tmp_path, recorded(tmp_path, 600), [at(700, session="s2")], {}, review_runs("s2")) == [None]


def test_the_summary_shows_the_start_up_the_digressions_and_the_review_waits():
    figures = dict(FIGURES, start_up={"session": "s-1", "requests": 2, "session_time_seconds": 60, "cost": 0.25},
                   digressions=[{"session": "s-2", "requests": 3, "session_time_seconds": 120, "cost": 0.5}],
                   review_waits=[{"review": 1, "seconds": 40, "duration": "40 seconds"}])
    text = measure_batch_show.summary(figures)
    assert "start-up and digressions" in text and "0.25" in text and "s-2" in text and "40 seconds" in text, text
    compared = measure_batch_show.compare("batch-1", figures, "batch-2", figures)
    assert "start-up cost" in compared and "digressions cost" in compared and "review wait" in compared, compared
