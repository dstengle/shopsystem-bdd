"""items' plain title and benefit of an item (r147-r149, i1621): a plain title `p<n>` (`Plain title p<n>`, or past the
plain title limit once a Given says it exceeds it) and a benefit `b<n>` (`What b<n> gives the person.`), written in
the item's file as `plain_title:` and `benefit:` by a Given; `work describe <item> --plain --benefit` run, the item's
file read back; its refusal naming the plain title and the limit; and the lines `work show` printed of them."""
import sys

F = sys.modules["shop_world_four"]
four, kind, parts = F.four, F.kind, F.parts
B, W = sys.modules["shop_backlog_world"], sys.modules["shop_work_queue_world"]

BOTH = ("backlog", "batches")
LIMIT = 60      # the plain title limit (spec/vocabulary/tracking.md)
KEYS = {"plain title": "plain_title", "benefit": "benefit"}


def said(step):
    """{name: text} of the scenario's plain titles and benefits."""
    return step.context.setdefault("described", {})


def text_of(step, k, name):
    """The text of the plain title or the benefit `name`."""
    default = "Plain title %s" % name if k == "plain title" else "What %s gives the person." % name
    return said(step).setdefault(name, default)


@four("GivenK", "plain title", *BOTH)
@four("GivenK", "benefit", *BOTH)
def given_text(step):
    """`a plain title p1`, `a benefit b1`: a text of its own."""
    text_of(step, step.term, step.names[0])


@four("GivenDoes", "exceed", *BOTH)
def given_exceeds(step):
    """`the plain title p1 exceeds the plain title limit`: its text one character longer than the limit."""
    k, name = parts(step)[0]
    if k != "plain title":
        return False
    said(step)[name] = ("Plain title %s " % name).ljust(LIMIT + 1, "x")
    assert len(said(step)[name]) > LIMIT


@four("GivenDoes", "has", *BOTH)
def given_has(step):
    """`the item i1 has the plain title p1` (the benefit b1): the item's file says it, in place of any before."""
    (k1, item), (k2, name) = parts(step)
    if k1 != "item" or k2 not in KEYS:
        return False
    B.write_item(step, item, **{KEYS[k2]: text_of(step, k2, name)})


@four("WhenRuns", "`work describe`", *BOTH)
def work_describe(step):
    """The item described with the texts of the plain title and the benefit the step gives, each by its option."""
    args = []
    for option, value in getattr(step, "options", None) or []:
        k, name = kind(value)
        args += [B.bare(option), text_of(step, k, name)]
        step.context.setdefault("described_with", {})[k] = text_of(step, k, name)
    B.run_work(step, "describe", B.ident(step.names[0]), *args)


def field(step, item, k):
    """The plain title or the benefit the item's file says, unquoted; None when it says none."""
    got = W.field(B.item_file(step, item), KEYS[k])
    return got[1:-1] if got and len(got) > 1 and got[0] == got[-1] == '"' else got


@four("ThenDoes", "write", *BOTH)     # the keep of the request pack, tried as a write first (requested.KEEPS)
@four("ThenDoes", "keep", *BOTH)
def keeps(step):
    """`work` keeps the plain title p2 (the benefit b2): the run committed an item file that says the text the person
    described the item with; p2 is that text from here on."""
    k, name = parts(step)[1]
    if k not in KEYS:
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    wanted = step.context.get("described_with", {}).get(k)
    files = [rel for rel in B.changed(step) if B.is_item_file(rel)]
    held = [B.name_of(step.context, rel) for rel in files]
    assert any(field(step, item, k) == wanted for item in held if item), (step.text, wanted, files)
    said(step)[name] = wanted
    for rel in files:
        B.in_commits(step, rel)


@four("ThenDoes", "has", *BOTH)
def has_then(step):
    """`the item i1 has the plain title p2` (the benefit b2): the item's file says its text."""
    (k1, item), (k2, name) = parts(step)
    if k1 != "item" or k2 not in KEYS:
        return False
    assert field(step, item, k2) == said(step)[name], (step.text, field(step, item, k2), said(step)[name])


@four("ThenDoes", "name", *BOTH)
def names_limit(step):
    """`work` names the plain title p1: its text in what the refusal said; the plain title limit: its words and
    its number of characters."""
    done = step.context["result"]
    told = done.stdout + done.stderr
    k, name = kind(step.nps[0])
    if k == "plain title" and name:
        assert said(step)[name] in told, (step.text, told)
    elif step.nps[0] == "the plain title limit":
        assert "plain title limit" in told and str(LIMIT) in told, (step.text, told)
    else:
        return False


@four("ThenPrints", "`work`", *BOTH)
def prints(step):
    """`work show` printed the item's plain title (benefit) on its own line, `plain title: <text>`."""
    k, name = kind(step.nps[0])
    if k not in KEYS:
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    line = "  %s: %s" % (k, said(step)[name])
    assert line in done.stdout.splitlines(), (step.text, line, done.stdout)
