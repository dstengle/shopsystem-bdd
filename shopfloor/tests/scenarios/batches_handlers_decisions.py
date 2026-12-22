"""Handlers of the design-decisions a batch's briefs hold (batches r574-r577, i1861), each taking only a step of these
scenarios (`mine`), first in its key's chain. A scenario's design-decision `d1` is a file of the decisions folder, a
judgement decision in force of its own summary and text that says no audience, until a Given says otherwise; the item
that refers to it names it in its header, as `work link decision` writes it. The batch brief is the one `work batch
start` writes, the review brief the one batches_handlers_driven_brief's When has `work batch brief` write."""
import sys
from pathlib import Path

from plumbing import layout

B, F = (sys.modules[n] for n in ("shop_backlog_world", "shop_world_four"))
four, parts = F.four, F.parts
GROUPS = {"r574", "r575", "r576", "r577"}
DECISION = ("---\nid: design-decision/ex.com/prod/ctx/decided-%(name)s\nkind: design-decision\n"
            "summary: What %(name)s decides, in one sentence.\nstatus: accepted\ntier: judgement\n---\n\n"
            "# %(name)s\n\n## Context\n\nWhy %(name)s came up.\n\n## Decision\n\nThe whole of what %(name)s decides:\n\n"
            "```text\nan example of %(name)s\n```\n")


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain, taking the steps of these scenarios alone."""
    def mark(fn):
        four(template, term, "batches")(lambda step: fn(step) if mine(step) else False)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def kinds(step):
    return [k for k, _ in parts(step)]


def path_of(step, name):
    return layout.located(step.repo).decisions / ("0001-decided-%s.md" % name)


def summary_of(name):
    return "What %s decides, in one sentence." % name


@first("GivenK", "design-decision")
def given_decision(step):
    """`a design-decision d1`: its file, a judgement decision in force that says no audience."""
    path = path_of(step, step.names[0])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(DECISION % {"name": step.names[0]})


@first("GivenK", "summary")
@first("GivenK", "review brief")
def given_thing(step):
    """`a summary s1`, `a review brief r1`: the decision's summary, and the brief the When has written."""


@first("GivenK_A", "design-decision")
def given_said(step):
    """The tier, the status or the audience of the decision, said in its frontmatter; `is not` leaves it unsaid."""
    path, key, value = path_of(step, step.names[0]), step.attribute, step.values[0].strip("`")
    lines = path.read_text().splitlines()
    kept = [line for line in lines if not line.startswith(key + ":")]
    if " is not " not in step.text:
        kept.insert(kept.index("---", 1), "%s: %s" % (key, value))
    path.write_text("\n".join(kept) + "\n")


@first("GivenDoes", "refer")
@first("GivenDoes", "refers")
def given_refers(step):
    """`the item i1 refers to the design-decision d1`: its header names it; `no item in the batch b1 refers to ...`:
    none does."""
    if step.text.startswith("no item "):
        return None
    if kinds(step) != ["item", "design-decision"]:
        return False
    (_, item), (_, name) = parts(step)
    B.write_item(step, item, decisions=["design-decision/decided-%s" % name])
    return None


first("GivenDoesNot", "refer")(given_refers)
first("GivenDoesNot", "refers")(given_refers)


@first("GivenDoes", "has")
def given_has(step):
    """`the design-decision d1 has the summary s1`: the one its file gives."""
    return None if kinds(step) == ["design-decision", "summary"] else False


@first("GivenDoes", "holds")
def given_holds(step):
    """`the review brief r1 holds the summary s1`: what the Then finds the brief does not."""
    return None if kinds(step) == ["review brief", "summary"] else False


def _review_brief(step):
    path = step.context.get("driven_brief", {}).get("brief")
    assert path is not None and Path(path).is_file(), (step.text, path)
    return Path(path).read_text(encoding="utf-8")


def _batch_brief(step):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    (written,) = layout.located(step.repo).worktrees.glob("batch-*-driver/brief.md")
    return written.read_text(encoding="utf-8")


@first("ThenDoes", "has")
def then_has(step):
    """`the design-decision d1 has the summary s1`: its file still gives it."""
    if kinds(step) != ["design-decision", "summary"]:
        return False
    name = parts(step)[0][1]
    assert "\nsummary: %s\n" % summary_of(name) in path_of(step, name).read_text(), step.text
    return None


@first("ThenDoes", "holds")
def then_holds(step):
    """`the batch brief b2 (the review brief r1) holds the design-decision d1`: the whole text of its file; `the review
    brief r1 holds the summary s1`: the decision's summary, and not its text, no item referring to it."""
    if kinds(step) == ["review brief", "summary"]:
        text = _review_brief(step)
        assert summary_of("d1") in text and "The whole of what d1 decides" not in text, (step.text, text)
        return None
    if kinds(step) not in (["batch brief", "design-decision"], ["review brief", "design-decision"]):
        return False
    text = _batch_brief(step) if kinds(step)[0] == "batch brief" else _review_brief(step)
    assert path_of(step, parts(step)[1][1]).read_text().strip() in text, (step.text, text)
    return None


for _verb in sys.modules["vocab"].vocab4.requested.KEEPS:      # every spelling of keep the step is tried as
    @first("ThenDoes", _verb)
    def then_kept(step):
        """`the batches service keeps the review brief r1`: the one the When wrote."""
        if kinds(step)[-1] != "review brief":
            return False
        assert _review_brief(step), step.text
        return None

    @first("ThenDoesNot", _verb)
    def then_not_kept(step):
        """`the batches service does not keep the review brief r1`, one that holds the summary of d1: the brief it wrote
        names d1 nowhere."""
        if kinds(step)[-1] != "review brief":
            return False
        text = _review_brief(step)
        assert "\n## Judgement decisions\n" in text, (step.text, text)
        assert summary_of("d1") not in text and "decided-d1" not in text, (step.text, text)
        return None
