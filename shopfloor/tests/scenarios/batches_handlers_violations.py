"""A finish or a submit whose workspace's specification holds a violation of a rule (batches r526, reviews r37, i1706):
"the workspace w1 has the specification s1", "the rule r1 has the violation v1" and "the specification s1 holds the
violation v1" are a commit on the first task's branch that adds the module `ledger` (`MODULE`), whose aggregate
`ledger` holds `entry`, an element no model declares, so the task's workspace, and the batch's with every branch
merged, holds a specification spec check fails as v_aggregate_undeclared (`RULE`), its violation detail the aggregate
and the element (`DETAIL`). The Thens: `work batch done` or `work batch review` refused, naming the rule and the
violation detail."""
import re
import sys

import spec_modules

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
NAME = "ledger"
RULE = "v_aggregate_undeclared"
DETAIL = "aggregate ledger, entry"
MODULE = ("---\nid: module/ex.com/prod/ctx/%s\nkind: module\nimports: []\n---\n\n# Ledger\n\n## Purpose\n\nThe ledger "
          "of entries.\n\n```model\nobject ledger\n  attributes: name (text)\n\naggregate ledger\n  holds: ledger; "
          "entry\n```\n" % NAME)


def _world(step):
    return step.context.get("violations")


@four("GivenK", "specification", *BOTH)
@four("GivenK", "rule", *BOTH)
@four("GivenK", "violation", *BOTH)
def introduced(step):
    """The specification, the rule and the violation: what the Givens of them say, built once the batch is made."""


@four("GivenDoes", "has", *BOTH)
def has_given(step):
    """The workspace has the specification (the task's, or the batch's with every branch merged); the rule has the
    violation."""
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) == ("worktree", "specification"):
        step.context["violations"] = {"specification": n2}
    elif (k1, k2) == ("rule", "violation") and _world(step) is not None:
        _world(step).update(rule=n1, violation=n2)
    else:
        return False


@four("GivenDoes", "holds", *BOTH)
def holds(step):
    """The specification holds the violation: the module `ledger`, its aggregate holding an undeclared element."""
    (k1, n1), (k2, n2) = parts(step)
    if _world(step) is None or (k1, k2) != ("specification", "violation"):
        return False
    assert (n1, n2) == (_world(step)["specification"], _world(step).get("violation")), (step.text, _world(step))
    _world(step)["held"] = True


@four("GivenK_A", "violation", *BOTH)
def given_cause(step):
    """`the cause of the violation v1 is not `requirement of another item``: the violation is of `RULE`, never `v_s3` (a
    requirement with no scenario that another item of the batch holds), which the finish lets through (r519, r526)."""
    if _world(step) is None or step.attribute != "cause" or " is not " not in step.text:
        return False
    assert step.values[0].strip("`") == "requirement of another item" and RULE != "v_s3", (step.text, RULE)
    _world(step)["cause"] = "specification content"


def add_module(step, name):
    """The module committed on the branch of the first task's item of the batch `name`, citing the item."""
    if not (_world(step) or {}).get("held"):
        return
    tasks = step.context["given"]["task"].values()
    item = next(t["item"] for t in tasks if t.get("batch", "b1") == name)
    branch = "%s-%s" % (T.batch_name(step, name), B.ident(item))
    top = T.outside(step) / ("tree-%s-ledger" % branch)
    T.git(step, "worktree", "add", "-q", str(top), branch)
    tree = top / W.prefix(step.repo)
    path = spec_modules.path(tree, NAME)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(MODULE)
    T.git(step, "add", "-A", cwd=tree)
    T.git(step, "commit", "-q", "-m", "add the ledger\n\nItem: %s" % B.ident(item), cwd=tree)
    T.git(step, "worktree", "remove", "--force", str(top))


T.AFTER_BATCH.append(add_module)


def _refused(step):
    done = step.context["result"]
    assert done.returncode == 1, (step.text, done.stdout, done.stderr)
    return done.stderr


@four("ThenDoes", "name", *BOTH)
def names(step):
    """The refusal names the rule the specification violates, or the violation's detail beside the rule's code."""
    k, name = parts(step)[1]
    if _world(step) is None or k not in ("rule", "violation detail"):
        return False
    if k == "rule":
        if name != _world(step).get("rule"):
            return False
        assert RULE in _refused(step), (step.text, step.context["result"].stderr)
    else:
        _world(step)["detail"] = name
        said = _refused(step)
        assert re.search(r"%s: [^;\n]*%s" % (RULE, re.escape(DETAIL)), said), (step.text, said)


@four("ThenDoes", "has", *BOTH)
def has_detail(step):
    """The violation has the violation detail the refusal names: the aggregate and the element it holds."""
    (k1, n1), (k2, n2) = parts(step)
    if _world(step) is None or (k1, k2) != ("violation", "violation detail"):
        return False
    assert (n1, n2) == (_world(step).get("violation"), _world(step).get("detail")), (step.text, _world(step))
    assert DETAIL in _refused(step), (step.text, step.context["result"].stderr)
