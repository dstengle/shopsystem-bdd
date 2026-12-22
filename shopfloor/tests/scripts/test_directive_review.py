"""directive_review beyond the scenarios of directives r15-r19 (i1896): the words that ask about the directives, a cache
that cannot be read or written, a program's reading of the live directives (`work directives --hook --json`), which
keeps no review notice, and the conversation message `work converse` gives each agent it runs."""
import datetime
import json
import subprocess

import directive
import directive_review
import pytest
import shop_converse
import shop_run
from plumbing import layout

DAY = datetime.date(2026, 12, 22)
OFFERS = ["an offer"]


@pytest.fixture
def cache(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
    monkeypatch.delenv(directive_review.MESSAGE, raising=False)
    return tmp_path / "cache"


@pytest.mark.parametrize(("message", "asks"), [
    ("Review my directives.", True), ("Is directive-30 still live?", True), ("What standing directions hold?", True),
    ("Is anything running?", False), ("Which direction do we take?", False), ("", False)])
def test_a_message_asks_about_the_directives_by_naming_them(message, asks):
    assert directive_review.asks(message) is asks


def test_the_review_is_offered_once_a_day_for_each_context(cache, tmp_path):
    assert directive_review.due(tmp_path / "a", OFFERS, DAY) == OFFERS
    assert directive_review.due(tmp_path / "a", OFFERS, DAY) == []
    assert directive_review.due(tmp_path / "b", OFFERS, DAY) == OFFERS
    assert directive_review.due(tmp_path / "a", OFFERS, DAY + datetime.timedelta(days=1)) == OFFERS


def test_no_notice_is_kept_when_no_review_is_due(cache, tmp_path):
    assert directive_review.due(tmp_path, [], DAY) == []
    assert not cache.exists()


def test_a_message_of_no_words_is_a_message_all_the_same(cache, tmp_path, monkeypatch):
    monkeypatch.setenv(directive_review.MESSAGE, "")
    assert directive_review.due(tmp_path, OFFERS, DAY) == []


def test_a_cache_that_cannot_be_used_offers_the_review_again(cache, tmp_path):
    cache.write_text("a file")
    assert [directive_review.due(tmp_path, OFFERS, DAY) for _ in range(2)] == [OFFERS, OFFERS]
    cache.unlink()
    path = directive_review.notice(tmp_path)
    path.parent.mkdir(parents=True)
    path.write_bytes(b"\xff\xfe")
    assert directive_review.due(tmp_path, OFFERS, DAY) == OFFERS


def test_a_program_that_reads_the_live_directives_uses_up_no_offer(cache, backlog_repo):
    """A graph's node reads them with --json (langgraph_nodes' `directives`) and shows the person nothing of them."""
    path = layout.located(backlog_repo).directives / "1.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(directive.render(directive.Directive(
        "directive-1", "directive/ex.com/prod/ctx/directive-1", "live", "2020-01-01", "quote-1", "Merge it.")))

    def hook(*options):
        return shop_run.run("work", "directives", "--hook", *options, cwd=backlog_repo).stdout
    read = json.loads(hook("--json"))["content"]
    assert "- directive-1 (quote-1" in read and directive.REVIEW not in read
    assert not cache.exists()
    assert directive.REVIEW in hook()
    assert directive.REVIEW not in hook()


def test_each_agent_of_a_conversation_is_given_the_message_it_replies_to(tmp_path):
    seen = []

    def run(args, env=None, **_):
        seen.append(env)
        return subprocess.CompletedProcess(args, 0, json.dumps({"result": "route: discuss"}), "")
    for node in (shop_converse.judge, shop_converse.answer, shop_converse.shape):
        node(tmp_path, "Why is it so?", "", run)
    assert [env[directive_review.MESSAGE] for env in seen] == ["Why is it so?"] * 3
    assert all("PATH" in env for env in seen)
