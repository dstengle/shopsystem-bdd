"""items' capability an item belongs to (r122-r126, b1214): a capability `c<n>` named `area-c<n>` (`says`), its file
written in the fixture's spec once a Given says it exists; an item placed in it by `work place --item --capability`,
the item's file then saying `capability: area-c<n>`; and what `work backlog` (the item's row) and `work show` (its
`capability:` line) print of it."""
import re
import sys

from plumbing import layout

F = sys.modules["shop_world_four"]
four, parts = F.four, F.parts
B, W = sys.modules["shop_backlog_world"], sys.modules["shop_work_queue_world"]

BOTH = ("backlog", "batches")


def said(step, name):
    """What the scenario's capability `c<n>` is named by in the fixture and in what `work` prints."""
    return step.context.setdefault("says", {}).setdefault(name, "area-%s" % name)


@four("GivenK", "capability", *BOTH)
def given_capability(step):
    """`a capability c1`: named; its file is written only once a Given says it exists."""
    said(step, step.names[0])


@four("GivenDoes", "exist", *BOTH)
@four("GivenDoesNot", "exist", *BOTH)
def capability_exists(step):
    """`the capability c1 exists`: its capability file in the fixture's spec; `does not exist`: none."""
    k, name = parts(step)[0]
    if k != "capability":
        return False
    path = layout.located(step.repo).capability(said(step, name))
    if step.template == "GivenDoes":
        B.index(step)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("---\nid: capability/ex.com/prod/ctx/%s\n---\n\n# %s\n" % (said(step, name), name))
    elif path.exists():
        path.unlink()


@four("GivenDoes", "belong", *BOTH)
def given_belongs(step):
    """`the item i1 belongs to the capability c1`: the item's file says `capability: area-c1`."""
    (k1, item), (k2, cap) = parts(step)
    if (k1, k2) != ("item", "capability"):
        return False
    B.write_item(step, item, capability=said(step, cap))


@four("WhenRuns", "`work place`", *BOTH)
def work_place(step):
    """The item placed in the capability the step names."""
    item = re.search(r"\bthe item (i\d+)", step.text).group(1)
    cap = re.search(r"\bthe capability (c\d+)", step.text).group(1)
    B.run_work(step, "place", "--item", B.ident(item), "--capability", said(step, cap))


def ran(step):
    """The arguments of the last `work` run, after `work`."""
    return W.runs(step)[-1]["args"][1:]


@four("ThenDoes", "belong", *BOTH)
def belongs(step):
    """The item's file says the capability; after `work backlog`, the item's row gives it too."""
    (k1, item), (k2, cap) = parts(step)
    if (k1, k2) != ("item", "capability"):
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    got = W.field(B.item_file(step, item), "capability")
    assert got == said(step, cap), (step.text, got)
    if ran(step)[:1] == ["backlog"]:
        line = B.row(done.stdout, item)
        assert line is not None and said(step, cap) in B.cells(line), (step.text, done.stdout)


@four("ThenPrints", "`work`", *BOTH)
def prints_capability(step):
    """`work backlog` printed the capability in the row of each item that belongs to it; `work show`, its line
    `capability: <name>`."""
    k, cap = F.kind(step.nps[0])
    if k != "capability":
        return False
    done, name = step.context["result"], said(step, cap)
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    if ran(step)[:1] == ["backlog"]:
        owners = [i for i, f in step.context.get("item_fields", {}).items() if f.get("capability") == name]
        assert owners, (step.text, "no item belongs to %s" % name)
        for item in owners:
            line = B.row(done.stdout, item)
            assert line is not None and name in B.cells(line), (step.text, done.stdout)
    else:
        assert re.search(r"^\s*capability: %s$" % re.escape(name), done.stdout, re.MULTILINE), (step.text,
                                                                                               done.stdout)
