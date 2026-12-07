"""Handlers of a batch measured with the agent model of each agent role (measurement r17, i1224), `local`s of
work_queue_world's table tried before telemetry_handlers', each returning False outside telemetry: an agent role given
is the reviewer, an agent model a variant the reviewer's default (opus) is not, in the order given (sonnet, then
haiku), the role has the model its last Given says (it has one), and the settings file holding it is the world's
`.shop/delivery.toml` with an `[agents]` table naming it. `the measurement service returns the agent model a3`: the
measurement kept gives the role's model among its knobs, `model.<role>`."""
import sys

W, T = (sys.modules[n] for n in ("shop_work_queue_world", "shop_batches_world"))
ROLE = "reviewer"
VARIANTS = ("sonnet", "haiku")


def ours(step):
    return sys.modules["vocab"].origin(step.request.node) == "telemetry"


def world(step):
    return step.context.setdefault("agent_models", {"models": {}, "roles": {}, "held": []})


def given(step):
    """`an agent model a2`, `an agent role a1`, `a settings file s1`."""
    if not ours(step) or step.kind not in ("agent model", "agent role", "settings file"):
        return False
    w = world(step)
    if step.kind == "agent model":
        w["models"][step.names[0]] = VARIANTS[len(w["models"]) % len(VARIANTS)]
    elif step.kind == "agent role":
        w["roles"].setdefault(step.names[0], None)
    return None


def given_does(step):
    """`the agent role a1 has the agent model a2`, `the settings file s1 holds the agent role a1`."""
    if not ours(step) or len(step.names) != 2:
        return False
    w = world(step)
    one, other = step.names
    if step.term == "has" and one in w["roles"] and other in w["models"]:
        w["roles"][one] = other
    elif step.term == "holds" and (step.subject or "").startswith("the settings file ") and other in w["roles"]:
        w["held"].append(other)
    else:
        return False
    rows = ['%s = "%s"\n' % (ROLE, w["models"][w["roles"][n]]) for n in w["held"] if w["roles"].get(n)]
    step.context["delivery"] = T.DELIVERY + ("[agents]\n" + "".join(rows) if rows else "")
    return None


def returns_model(step):
    """`the measurement service returns the agent model a3`, read as what `measure` prints and as what it writes: the
    kept measurement's knob `model.reviewer`, so that neither reading passes without it."""
    if not ours(step) or not step.nps or not step.nps[0].startswith("the agent model "):
        return False
    done = step.context["world"]
    assert done.code == 0, done.err
    want = world(step)["models"][step.names[-1]]
    assert done.figures()["knobs"].get("model.%s" % ROLE) == want, (step.text, want, done.figures()["knobs"])
    return None


for _kind in ("agent model", "agent role", "settings file"):
    W.local("GivenK", _kind)(given)
W.local("GivenDoes")(given_does)
W.local("ThenPrints")(returns_model)
W.local("ThenDoes")(returns_model)
