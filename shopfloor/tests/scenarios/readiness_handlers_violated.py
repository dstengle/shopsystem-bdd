"""items#r175's Givens and Thens (i1709), `local` handlers loaded after readiness_handlers_givens.py and so tried
before it, in the domain-model fixture's spec (readiness_handlers_unheld's): the item holds a notebook line the bar
passes and a model line of the notes module, the aggregate `note` holding `ledger`, an element no model declares, so
the specification with its lines laid in holds a violation of `v_aggregate_undeclared` (`RULE`) that names neither a
group nor a requirement of the item, its violation detail the aggregate and the element (`DETAIL`). What `work
ready` names the rule by (`says`); the Thens read the violation detail beside the rule's code in its refusal."""
import re
import sys

B = sys.modules["shop_backlog_world"]
W = sys.modules["shop_work_queue_world"]
RULE = "v_aggregate_undeclared"
DETAIL = "aggregate note, ledger"
MODEL = "### notes model\n\n```model\naggregate note\n  holds: note; ledger\n```"


def _unheld():
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/readiness_handlers_unheld.py"))


def mine(step):
    """True when the step is of items' scenario of r175."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    return requested.capability(step.request.node) == "items" and found is not None and "r175" in found.tags


def _world(step):
    return step.context.setdefault("violated", {})


@W.local("GivenK")
def given_named(step):
    """`a specification s1`, `a violation v1`; `a rule r1`: named `v_aggregate_undeclared`."""
    if not mine(step) or step.kind not in ("specification", "violation", "rule"):
        return False
    if step.kind == "rule":
        step.context.setdefault("says", {})[step.names[0]] = RULE
    return None


@W.local("GivenDoes")
def given_held(step):
    """`the item i1 has the specification s1`, `the rule r1 has the violation v1`; `the specification s1 holds the
    violation v1`: the item's notebook line and its model line, in the domain-model fixture's spec."""
    if not mine(step) or step.subject.startswith("the status "):
        return False
    if step.term in ("holds", "hold") and step.subject.startswith("the specification "):
        _unheld()._spec(step)
        B.write_item(step, "i1", sections={"Requirements": _unheld().LINE + "\n\n" + MODEL})
    elif step.term in ("has", "have") and step.subject.startswith("the rule "):
        _world(step)["violation"] = step.names[-1]
    return None


def _said(step):
    done = step.context["result"]
    return done.stdout + done.stderr


@W.local("ThenDoes")
def then_detail(step):
    """`the backlog service names the violation detail v2`: the aggregate and the element beside the rule's code;
    `the violation v1 has the violation detail v2`: the detail named is of the Givens' violation."""
    if not mine(step) or not step.nps:
        return False
    if step.term in ("names", "name") and step.nps[-1].startswith("the violation detail "):
        said = _said(step)
        assert re.search(r"%s[^\n]*%s" % (RULE, re.escape(DETAIL)), said), (step.text, said)
        _world(step)["detail"] = step.names[-1]
        return None
    if step.term in ("has", "have") and step.subject.startswith("the violation "):
        assert (step.names[0], step.names[-1]) == (_world(step).get("violation"), _world(step).get("detail")), (
            step.text, _world(step))
        assert DETAIL in _said(step), (step.text, _said(step))
        return None
    return False
