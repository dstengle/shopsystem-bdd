"""items r128-r130 (b1097): an item's id of the item id form, `i<n>`, or of the earlier one, `b<n>`, each taking only a
step of a scenario of its groups (`mine`), first in its key's chain. The item i1 is written at the When with the id
its form gives it (`b7` of the earlier form, `i7` of the item id form), beside the world's own item `i90` (`i4`) of the
item id form below it (r128: a new id goes above every id, of either form); `work idea` is run on that backlog, or `work
show` on i1. An item another Given names is the one `work idea` writes (backlog_world's `bind_written`), and an item
id a Then names first is bound to the id of the item it is of (one no item names yet to the item the run wrote), so
the Thens compare the ids `work` gave."""
import re
import sys
from pathlib import Path

W, B, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_world_four"))
four, parts = F.four, F.parts
GROUPS = {"g128", "g129", "g130"}
FORMS = {"the item id form": "i", "the earlier item id form": "b"}
NUMBER = 7      # the number of i1's id
OWN = "i90"     # the world's own item, its id of the item id form below i1's


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "items" and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, "items")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def ids(step):
    """What the scenario keeps: {"of": item id name -> item name, "form": item id name -> `i` or `b`, "id": item id
    name -> the id it is}."""
    return step.context.setdefault("item_ids", {"of": {}, "form": {}, "id": {}})


def write(step, name, ident):
    """The item `name` written as backlog_world writes it, under the id `ident` in place of backlog_world's."""
    path = B.write_item(step, name)
    text = path.read_text().replace("/%s\n" % path.stem, "/%s\n" % ident, 1)
    path.unlink()
    moved = path.with_name("%s.md" % ident)
    moved.write_text(text)
    step.context["items"][name] = Path(step.context["items"][name]).with_name(moved.name).as_posix()
    step.context["says"][name] = '%s "Title of %s"' % (ident, name)


@first("GivenK", "item id")
@first("GivenK", "idea")
@first("GivenK", "item")
def given_thing(step):
    """An item id, an idea or an item: made by what the Givens say of it, written at the When."""
    if not mine(step):
        return False


@first("GivenDoes", "has")
def given_has(step):
    """`the item i1 has the item id i2`."""
    if not mine(step):
        return False
    ids(step)["of"][step.names[1]] = step.names[0]


@first("GivenDoes", "conform")
def given_conforms(step):
    """`the item id i2 conforms to the item id form` (to the earlier item id form)."""
    if not mine(step):
        return False
    ids(step)["form"][step.names[0]] = FORMS[step.nps[-1]]


def _backlog(step):
    """i1 under the id its form gives it (the earlier form where no Given gives one, so r128's backlog holds both
    forms, `b7` above the world's own `i4`), and the world's own item."""
    for id_name, name in ids(step)["of"].items():
        ident = "%s%d" % (ids(step)["form"].get(id_name, "b"), NUMBER)
        write(step, name, ident)
        ids(step)["id"][id_name] = ident
    write(step, OWN, "i%d" % (NUMBER - 3))
    step.context["item_ids_before"] = set(step.context["items"].values())


@first("WhenRuns", "`work idea`")
def notes(step):
    if not mine(step):
        return False
    _backlog(step)
    B.run_work(step, "idea", "A new idea")


@first("WhenRuns", "`work show`")
def shows(step):
    if not mine(step):
        return False
    _backlog(step)
    name = step.names[-1]
    B.run_work(step, "show", Path(step.context["items"][name]).stem)


def _done(step):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)


def _id_of(step, name):
    """The id of the item `name` as its file has it: its file name, and the end of its `id:`."""
    path = B.item_file(step, name)
    assert W.field(path, "id").endswith("/%s" % path.stem), (path, W.field(path, "id"))
    return path.stem


@first("ThenDoes", "write")
def keeps(step):
    """`work` writes the item i4: the item file the run wrote, bound to i4."""
    if not mine(step):
        return False
    _done(step)
    B.bind_written(step, step.names[-1])


@first("ThenDoes", "has")
def has_id(step):
    """`the item i1 has the item id i6`: an item id a Then names first is bound to the id of the item; one bound
    before is the item's id still."""
    if not mine(step):
        return False
    _done(step)
    item, id_name = step.names
    if not B.item_rel(step.context, item):
        B.bind_written(step, item)
    found = _id_of(step, item)
    assert ids(step)["id"].setdefault(id_name, found) == found, (step.text, ids(step)["id"], found)


def _bound(step, id_name):
    """The id the item id `id_name` is: one a Given or a Then gave, else the id of the item file the run wrote."""
    if id_name not in ids(step)["id"]:
        _done(step)
        written = [rel for rel in B.changed(step) if B.is_item_file(rel)]
        assert len(written) == 1, (id_name, written)
        ids(step)["id"][id_name] = Path(written[0]).stem
    return ids(step)["id"][id_name]


def _number(ident):
    return int(re.fullmatch(r"[bi]([1-9]\d*)", ident).group(1))


@first("ThenDoes", "exceed")
def exceeds(step):
    """`the item id i5 exceeds the item id i6`: its number is the higher, whatever form each has."""
    if not mine(step):
        return False
    high, low = (_bound(step, n) for n in step.names)
    assert _number(high) > _number(low), (step.text, high, low)


@first("ThenDoes", "conform")
def conforms(step):
    """`the item id i5 conforms to the item id form`: `i<n>`."""
    if not mine(step):
        return False
    found = _bound(step, step.names[0])
    assert re.fullmatch(r"%s[1-9]\d*" % FORMS[step.nps[-1]], found), (step.text, found)


@first("ThenDoesNot", "change")
def keeps_ids(step):
    """`the backlog service does not change the item id i5`: no item id is changed, the new item's nor any the backlog
    had: every item file written before the run is there under its id, and the run added a file and changed none."""
    if not mine(step):
        return False
    _done(step)
    for name, rel in step.context["items"].items():
        assert (step.repo / rel).is_file(), (step.text, rel)
        assert _id_of(step, name) == Path(rel).stem
    changed = [rel for rel in B.changed(step) if B.is_item_file(rel)]
    assert len(changed) == 1 and changed[0] not in step.context["item_ids_before"], (step.text, changed)
