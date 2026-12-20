"""A submit whose merged specification has a group with no scenario (reviews r35, i1702): "the workspace w1 holds the
capability c1", "the capability c1 has the requirement group r1" and "the requirement group r1 violates `v_s3`" are a
commit on the first item's branch that adds the capability `ledger` (`CAPABILITY`), a service capability of one group
whose one line is a line of "always" no step words, and no feature, so the batch's workspace, every branch merged,
holds a group spec check fails as v_s3. The Thens: `work batch review` refused, naming the group `ledger#g1` and
`v_s3`. Of a task's finish (batches r519, r520, i1761), the capability has the requirement r1: its one requirement is
under its own heading, in no group (`ALONE`), and "the item i2 holds the requirement r1" writes it in the requirement lines of
that item, the task's own or another of the batch, once the batch is made."""
import sys

import backlog_items
from plumbing import layout

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
NAME = "ledger"
GROUP, REQUIREMENT = "%s#g1" % NAME, "%s#r1" % NAME
KINDS = ("requirement group", "requirement")
CAPABILITY = ("---\nid: capability/ex.com/prod/ctx/%s\nkind: capability\ntitle: Ledger\nnarrator: the person\n"
              "group: service\nlanguage: codified-2\nretired: []\n---\n\n# Ledger\n\n## Behaviour\n\n"
              "### [g1] An initiative fulfils a request\n- [r1] An initiative always fulfils a request.\n" % NAME)
ALONE = CAPABILITY.replace("### [g1]", "### [r1]").replace("- [r1] ", "")


def first(template, term):
    """`four`, the handler put first in its key's chain, before batches_handlers_amend's of an item's requirement."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _world(step):
    return step.context.get("scenarioless")


@four("GivenDoes", "holds", *BOTH)
def holds_capability(step):
    """The workspace holds the capability: a commit of the first item's branch adds it."""
    (k1, _), (k2, capability) = parts(step)
    if (k1, k2) != ("worktree", "capability"):
        return False
    step.context["scenarioless"] = {"capability": capability}


@four("GivenDoes", "has", *BOTH)
def has_unit(step):
    """The capability has the requirement group, its one group `ledger#g1`, or the requirement, `ledger#r1` in no group."""
    (k1, _), (kind, name) = parts(step)
    if k1 != "capability" or kind not in KINDS or _world(step) is None:
        return False
    _world(step).update(kind=kind, unit=name)


@four("GivenDoes", "violate", *BOTH)
def violates(step):
    """The requirement group, or the requirement, violates `v_s3`: its line one no step words, and no feature of the
    capability."""
    w = _world(step)
    if w is None or parts(step)[0] != (w.get("kind"), w.get("unit")) or step.nps != ["`v_s3`"]:
        return False


@first("GivenDoes", "holds")
def item_holds_unit(step):
    """The item holds the requirement: its requirement lines lay the capability's one line (`holding`)."""
    (k1, item), held = parts(step)
    if _world(step) is None or k1 != "item" or held != (_world(step).get("kind"), _world(step).get("unit")):
        return False
    _world(step)["holder"] = item


def holding(step, name):
    """The requirement written in the lines of the item that holds it, in the group an item writes it in,
    beside the lines the batch `name` gave it, committed on main: its own branch is made before, so only the first item's holds the capability."""
    holder = (_world(step) or {}).get("holder")
    if holder is None or step.context["given"]["item"][holder]["batch"] != name:
        return
    sections = dict(step.context["item_fields"][holder]["sections"])
    sections["Requirements"] += "\n\n### %s\n\n%s" % (NAME, CAPABILITY.split("## Behaviour\n\n")[1].replace(
        "### [g1]", "#### [g1]").rstrip())
    B.write_item(step, holder, sections=sections)
    W.init(step.repo)
    assert "#### [g1]" in backlog_items.find(step.repo, B.ident(holder)).sections["Requirements"], holder


T.AFTER_BATCH.append(holding)


def add_capability(step, name):
    """The capability committed on the first in-batch item's branch of the batch `name`, citing the item."""
    if _world(step) is None:
        return
    item = next(i for i, f in step.context["given"]["item"].items() if f["batch"] == name)
    branch = "%s-%s" % (T.batch_name(step, name), B.ident(item))
    top = T.outside(step) / ("tree-%s-ledger" % branch)
    T.git(step, "worktree", "add", "-q", str(top), branch)
    tree = top / W.prefix(step.repo)
    path = layout.located(tree).capability(NAME)
    path.write_text(ALONE if _world(step)["kind"] == "requirement" else CAPABILITY)
    T.git(step, "add", "-A", cwd=tree)
    T.git(step, "commit", "-q", "-m", "add the ledger\n\nItem: %s" % B.ident(item), cwd=tree)
    T.git(step, "worktree", "remove", "--force", str(top))


T.AFTER_BATCH.append(add_capability)


@four("ThenDoes", "name", *BOTH)
def names(step):
    """The refusal names the group `ledger#g1`, or the requirement `ledger#r1`, and `v_s3`."""
    k, name = parts(step)[1]
    if _world(step) is None or (k, name) not in ((_world(step).get("kind"), _world(step).get("unit")), ("`v_s3`", None)):
        return False
    done = step.context["result"]
    said = "v_s3" if not name else GROUP if k == "requirement group" else REQUIREMENT
    assert done.returncode == 1 and said in done.stderr, (step.text, said, done.stdout, done.stderr)
