"""batch_decisions (i1861): the whole text of each design-decision a batch's items refer to, once, in a fence no fence of
its own closes, and the summaries of the judgement decisions for any code; and decision_amend's `amended` given an
audience."""
from types import SimpleNamespace

import batch_decisions
import decision_amend
from plumbing import layout

ID = "design-decision/ex.com/prod/ctx/%s"
TEXT = ("---\nid: " + ID + "\nsummary: \"Of %s.\"\nstatus: accepted\ntier: judgement\n%s---\n\n# %s\n\n## Decision\n\n"
        "````text\nSo.\n````\n")


def decide(root, name, more=""):
    path = layout.located(root).decisions / ("0001-%s.md" % name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT % (name, name, more, name))
    return path.read_text()


def item(name, *decisions):
    return SimpleNamespace(name=name, title="T", decisions=tuple("design-decision/%s" % d for d in decisions))


def test_a_decision_two_items_refer_to_is_given_whole_once(tmp_path):
    text = decide(tmp_path, "one")
    decide(tmp_path, "two")
    said = batch_decisions.whole(tmp_path, [item("i1", "one"), item("i2", "one"), item("i3")])
    assert said == '### one\n\nReferred to by i1 "T", i2 "T".\n\n`````markdown\n%s`````' % text


def test_no_decision_referred_to_is_said(tmp_path):
    assert batch_decisions.whole(tmp_path, [item("i1")]).startswith("none: ")
    assert batch_decisions.any_code(tmp_path).startswith("none: ")


def test_only_a_decision_for_any_code_is_summarised(tmp_path):
    decide(tmp_path, "one", "audience: any code\n")
    decide(tmp_path, "two")
    path = layout.located(tmp_path).relative(layout.located(tmp_path).decisions / "0001-one.md")
    assert batch_decisions.any_code(tmp_path) == "- %s: Of one." % path


def test_an_audience_is_said_once_after_the_tier():
    text = "---\nid: d\ntier: judgement\nby: me\n---\n\n# D\n"
    once = decision_amend.amended(text, {}, "any code")
    assert once == "---\nid: d\ntier: judgement\naudience: any code\nby: me\n---\n\n# D\n"
    assert decision_amend.amended(once, {}, "any code") == once
