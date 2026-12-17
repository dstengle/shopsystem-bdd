"""The default adapters of a context run's questions (context-runs r48-r50, i1720): the external dependencies a
design-decision names that the bounded context does not hold (context_dependencies), the person told of a
design-decision, and asked about one, their answer kept as a design-decision (context_questions)."""
import json

import context_dependencies
import context_questions
import decision_write
import pytest
import transactions_mailbox
from plumbing import layout
from plumbing.shop_refused import Refused

T = {"id": "s1-1", "use_case": "notes.archive", "asker": "example.org"}
QUESTIONS = context_questions.product_questions.QUESTIONS


def _decision(root, text):
    folder = layout.located(root).decisions
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "0301-notes-are-kept.md").write_text("# 0301. Notes are kept\n\n%s\n" % text, encoding="utf-8")


def _held(root, *names):
    path = layout.located(root).delivery
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("[context]\ndependencies = [%s]\n" % ", ".join('"%s"' % n for n in names), encoding="utf-8")


def test_unheld_gives_each_named_dependency_the_context_does_not_hold(tmp_path):
    _decision(tmp_path, "It uses external dependency `requests` and external dependency `stripe`, and "
                        "external dependency `requests` again.")
    _held(tmp_path, "stripe")
    assert context_dependencies.unheld(tmp_path, T, "0301") == ["requests"]


def test_a_context_with_no_settings_holds_no_dependency(tmp_path):
    _decision(tmp_path, "It uses external dependency `requests`.")
    assert context_dependencies.unheld(tmp_path, T, "0301") == ["requests"]
    _decision(tmp_path, "It uses nothing new.")
    assert context_dependencies.unheld(tmp_path, T, "0301") == []


def test_unheld_of_a_missing_design_decision_fails_naming_the_transaction(tmp_path):
    with pytest.raises(Refused) as why:
        context_dependencies.unheld(tmp_path, T, "0999")
    assert why.value.names == ["transaction:s1-1"]


def _messages(thread):
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(thread.glob("*.json"))]


def test_tell_adds_a_message_each_time_without_a_question(tmp_path):
    context_questions.tell_about_transaction(tmp_path, T, "0301")
    context_questions.tell_about_transaction(tmp_path, T, "0302")
    thread = context_questions.told(tmp_path, T, "0303")
    assert [m["design_decision"] for m in _messages(thread)] == ["0301", "0302", "0303"]
    assert all(m["type"] == "tell" for m in _messages(thread))
    assert not context_questions.product_questions.threads(tmp_path, T["id"])


def test_ask_waits_for_the_answer_and_keeps_it_as_a_design_decision(tmp_path, monkeypatch):
    _decision(tmp_path, "It needs upstream use case `tags.list` of `tags`, with external dependency `requests`.")
    kept = {}
    monkeypatch.setattr(decision_write, "write", lambda root, title, **kw: kept.update(kw, title=title) or "d.md")
    waits = []

    def wait(_seconds):     # the person answers while the run waits
        waits.append(1)
        thread = transactions_mailbox.mailboxes(tmp_path) / QUESTIONS / "s1-1-1"
        (thread / "0002-answer.json").write_text(json.dumps({"type": "answer", "answer": "Take it."}))

    assert context_questions.ask_about_transaction(tmp_path, T, "0301", ["requests"], wait=wait) == "d.md"
    assert waits == [1] and kept["tier"] == "judgement"
    assert kept["wording"].startswith("Take it.") and "upstream use case `tags.list` of `tags`" in kept["wording"]
    question = _messages(transactions_mailbox.mailboxes(tmp_path) / QUESTIONS / "s1-1-1")[0]
    assert question["external_dependencies"] == ["requests"] and question["design_decision"] == "0301"
