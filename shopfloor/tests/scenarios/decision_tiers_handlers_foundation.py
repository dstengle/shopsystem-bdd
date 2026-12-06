"""Handlers of decisions' foundations (b172, r29-r32): the Given of what a foundation refers to (a universal
condition a Given wrote, or no universal condition: the id of another design-decision, written beside it), kept as
the scenario's `foundation` that `work decision` and `work decision --amend` are given with `--rests-on` and that a
design-decision's `rests_on` names; and the Then that the design-decision `work decision` wrote verifies the universal
condition: its `rests_on` names it."""
import re
import sys

from plumbing import layout, plugin_home
from vocab import handler

W = sys.modules["shop_work_queue_world"]
sys.modules.setdefault("shop_decision_tiers_handlers_foundation", sys.modules[__name__])     # the When's, by name
UNIVERSAL = "- [U%d] `work` shall commit every transition.\n"


def tiers():
    """decision_tiers_handlers.py, loaded once under its shared name."""
    if "shop_decision_tiers_handlers" not in sys.modules:
        import importlib.util
        here = layout.located(plugin_home.PLACE).scenarios
        spec = importlib.util.spec_from_file_location("shop_decision_tiers_handlers",
                                                      here / "decision_tiers_handlers.py")
        sys.modules["shop_decision_tiers_handlers"] = module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return sys.modules["shop_decision_tiers_handlers"]


def default(step):
    """The scenario's foundation; with none a Given said, the universal condition U9, written into spec/universal.md
    when the repository has none (what `work decision` accepts as a foundation)."""
    if step.context.get("foundation"):
        return step.context["foundation"]
    D = tiers()
    universal = layout.located(step.repo).universal
    if not universal.is_file():
        universal.parent.mkdir(parents=True, exist_ok=True)
        universal.write_text(D.UNIVERSAL % (D.PATH, UNIVERSAL % 9))
    return "universal-condition/%s/u9" % D.PATH


@W.local("GivenDoes")
def refers(step):
    """`the foundation f1 refers to the universal condition u1`: f1 is u1's id; `... refers to no universal
    condition`: f1 is the id of a design-decision, written with the name `<f1>-decided`."""
    if not step.text.startswith("the foundation ") or not re.search(r" refers? to ", step.text):
        return False
    D = tiers()
    name = D.bare(step.names[0])
    if " to no universal condition" in step.text:
        other = "%s-decided" % name
        D.decision(step, other, tier="judgement")
        value = "design-decision/%s/%s" % (D.PATH, other)
    else:
        value = step.context["says"][D.bare(step.names[1])]
    step.context["foundation"] = value
    D.says(step, name, value)


@handler("ThenDoes", "verify")
def verifies(step):
    """`the design-decision d2 verifies the universal condition u1`: the decision `work decision` printed names u1's
    id under its `rests_on`."""
    D = tiers()
    done = step.context["result"]
    assert done.returncode == 0, done.stderr
    rel = done.stdout.strip().splitlines()[-1]
    rests_on = [x.strip() for x in D.fields(step, rel.rsplit("/", 1)[-1][:-3]).get("rests_on", "").strip("[]")
                .split(",") if x.strip()]
    assert rests_on == [step.context["says"][D.bare(step.names[1])]], (rests_on, rel)
    return None


@W.local("GivenK")
def decision_after_foundation(step):
    """`a design-decision d1` after a Given of what a foundation refers to: a decision in force of the judgement tier,
    written whole, which the output names by its id."""
    if step.kind != "design-decision" or not step.context.get("foundation"):
        return False
    D = tiers()
    name = D.bare(step.names[0])
    D.decision(step, name, tier="judgement")
    D.says(step, name, "design-decision/%s/%s" % (D.PATH, name))
