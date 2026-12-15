"""items' go-ahead of an item (r150, r151, i1632; decision 0213): `the go-ahead of the item i1 is `granted`` written as
the item's frontmatter `go_ahead: granted` (backlog_world's `write_item`); `work go-ahead <item>` and `work withdraw
go-ahead <item>` run; and the Then that `work` sets the go-ahead of the item to `v`, read off its file after a run that
completed, the item file in the run's commit."""
import re
import sys

F = sys.modules["shop_world_four"]
four = F.four
B = sys.modules["shop_backlog_world"]
W = sys.modules["shop_work_queue_world"]

ALL = ("items", "backlog", "batches")


@four("GivenK_A", "item", *ALL)
def given_go_ahead(step):
    """`the go-ahead of the item i1 is `granted`` (or `withheld`): the item's file says `go_ahead: <v>`."""
    if step.attribute != "go-ahead":
        return False
    B.write_item(step, step.names[0], go_ahead=B.bare(step.values[0]))


@four("WhenRuns", "`work go-ahead`", *ALL)
def work_go_ahead(step):
    B.run_work(step, "go-ahead", B.ident(step.names[-1]))


@four("WhenRuns", "`work withdraw go-ahead`", *ALL)
def work_withdraw_go_ahead(step):
    B.run_work(step, "withdraw", "go-ahead", B.ident(step.names[-1]))


def _loaded(file):
    """A handler module loaded before this one by the handlers' glob."""
    return next(m for n, m in list(sys.modules.items())
                if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("/" + file))


def _split(name, file):
    """backlog's handler `name` of an item split, taken in items' own split (r152) alone: a scenario of items that
    splits an item."""
    def run(step):
        if not any(" splits the item " in t for t in W.scenario_texts(step)):
            return False
        return getattr(_loaded(file), name)(step)
    return run


four("GivenK", "requirement", "items")(_split("given_requirement", "backlog_handlers_split.py"))
four("GivenDoes", "holds", "items")(_split("item_holds", "backlog_handlers_split.py"))
four("WhenRuns", "`work split`", "items")(_split("work_split", "backlog_handlers_split.py"))
four("ThenDoes", "write", "items")(_split("writes_item", "backlog_handlers4.py"))


@four("ThenDoes", "set", *ALL)
def sets_go_ahead(step):
    """`work` sets the go-ahead of the item i1 to `v`: the run completed, the item's file says `go_ahead: v` and the
    run's commit holds it."""
    found = re.match(r"^`work` sets the go-ahead of the item (i\d+) to `([^`]+)`$", step.text)
    if not found:
        return False
    name, value = found.groups()
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    got = W.field(B.item_file(step, name), "go_ahead")
    assert got == value, (step.text, got)
    B.in_commits(step, B.item_rel(step.context, name))
