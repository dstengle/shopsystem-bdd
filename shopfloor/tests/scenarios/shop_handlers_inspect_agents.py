"""Handlers of features/shop.feature's inspection of a settings file's agent roles (shop r23, i1224), beside
shop_handlers_inspect.py, whose world and run they share; each a `work_queue_world.local` tried before its. An agent
role given is the judge, an agent model given `opus`, or, once a Given says it does not conform to the delivery
settings form, `gpt` (`OUTSIDE`); the settings file holding the role is `[agents]` of the context's delivery settings,
written before shop_handlers_inspect's `runs` commits the repository. `names the agent role a1`: the one error names
`agent role:judge`."""
import hashlib
import sys
from pathlib import Path

from plumbing import layout

HERE = Path(__file__).resolve().parent
I = sys.modules["shop_handlers_%s" % hashlib.sha256(str(HERE / "shop_handlers_inspect.py").encode()).hexdigest()[:12]]
W = sys.modules["shop_work_queue_world"]
ROLE = "judge"
OUTSIDE = "gpt"


def world(step):
    return step.context.setdefault("inspect_agents", {"roles": {}, "models": {}, "held": []})


def given_instance(step):
    """`an agent role a1`, `an agent model a2`, `a settings file s1`."""
    if not I.ours(step) or step.kind not in ("agent role", "agent model", "settings file"):
        return False
    if step.kind == "agent role":
        world(step)["roles"].setdefault(step.names[0], None)
    elif step.kind == "agent model":
        world(step)["models"][step.names[0]] = "opus"


def given_does(step):
    """`the settings file s1 holds the agent role a1`, `the agent role a1 has the agent model a2`."""
    if not I.ours(step) or not step.subject or len(step.names) != 2:
        return False
    w = world(step)
    if step.term == "holds" and step.subject.startswith("the settings file ") and step.names[1] in w["roles"]:
        w["held"].append(step.names[1])
    elif step.term == "has" and step.subject.startswith("the agent role ") and step.names[1] in w["models"]:
        w["roles"][step.names[0]] = step.names[1]
    else:
        return False


def given_not(step):
    """`the agent model a2 does not conform to the delivery settings form`."""
    if not I.ours(step) or step.term != "conform" or not (step.subject or "").startswith("the agent model "):
        return False
    world(step)["models"][step.names[0]] = OUTSIDE


def runs(step):
    """The settings file written, then shop_handlers_inspect's run."""
    if not I.ours(step) or step.term != "`work inspect`":
        return False
    w = world(step)
    rows = ['%s = "%s"\n' % (ROLE, w["models"][w["roles"][n]]) for n in w["held"] if w["roles"].get(n)]
    if rows:
        lay = layout.located(step.repo)
        lay.delivery.parent.mkdir(parents=True, exist_ok=True)
        lay.delivery.write_text("[agents]\n" + "".join(rows))
    return False


def names(step):
    """`names the agent role a1`."""
    if not I.ours(step) or step.term != "name" or not step.nps[0].startswith("the agent role "):
        return False
    assert [e["names"] for e in I.envelope(step)["errors"]] == [["agent role:%s" % ROLE]], step.context["result"].stdout


W.local("GivenK")(given_instance)
W.local("GivenDoes")(given_does)
W.local("GivenDoesNot")(given_not)
W.local("WhenRuns")(runs)
W.local("ThenDoes")(names)
