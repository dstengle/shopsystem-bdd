"""Handlers of decisions' audience of a design-decision (i1861: r46, r47), over decision_tiers_handlers' decision files:
the Thens that the decision `work decision --audience` wrote, or `work decision --amend --audience` amended, says it
under its frontmatter's `audience`, the amended one with nothing else of it changed. The two Whens are
decision_tiers_handlers' and decision_tiers_handlers_amend's."""
import sys

W = sys.modules["shop_work_queue_world"]


def tiers():
    """decision_tiers_handlers.py, asked for when a step runs and never at import."""
    return sys.modules["shop_decision_tiers_handlers_foundation"].tiers()


def _lines(text):
    return text[4:].split("\n---\n", 1)[0].splitlines()


def _said(step):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    return step.repo / done.stdout.strip().splitlines()[-1]


@W.local("ThenK_A", "design-decision")
def written_for(step):
    """`the audience of the design-decision d2 is `any code``: the decision the run wrote says so."""
    if step.attribute != "audience":
        return False
    text = _said(step).read_text()
    assert "audience: %s" % tiers().bare(step.values[0]) in _lines(text), text
    return None


@W.local("ThenDoes")
def amended_for(step):
    """`the decisions service sets the audience of the design-decision d1 to `any code``: d1 says so, and reads as it
    did with that line alone added."""
    if step.term != "set" or " the audience of the design-decision " not in step.text or "amending" not in step.context:
        return False
    amending, line = step.context["amending"], "audience: %s" % tiers().bare(step.values[0])
    text = amending["path"].read_text()
    assert _said(step) == amending["path"] and line in _lines(text), (step.text, text)
    assert [x for x in text.splitlines() if x != line] == amending["before"].splitlines(), text
    return None
