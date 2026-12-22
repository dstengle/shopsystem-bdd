"""items r248, r249, r251 and r252 (i1895), beside conversation_handlers_display.py and first in their keys' chains: a
message that holds a batch mention, displayed with `work display --message` from where the session works. At the When
the shop the Givens describe is written: the scenario's repository its shop folder, each context folder a bounded
context in it that the shop file lists by its context name, and the shop file's record context (the scenario's, else
one named `elsewhere`), which holds another batch of the same number, of items of its own, so that a batch of the
wrong bounded context is seen. A session of which no Given says where it works works in that record context."""
import re
import sys

import backlog_items
import batch_plan
from plumbing import layout, shop_layout

W, B, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_world_four"))
KINDS = ("session", "context folder", "context name", "shop folder", "shop file", "record context", "batch", "item",
         "batch mention", "message", "item id", "title")
NAMES = {"c2": "messaging", "c3": "interfaces"}     # the text of each context name of the scenarios
OTHERS = ("b71", "b72")                             # the items of the record context's batch of the same number


def mine(step):
    return any(" batch mention " in text for text in W.scenario_texts(step))


def first(template, term):
    """`four`, the handler put first in its key's chain and taking only a step of a scenario with a batch mention."""
    def mark(fn):
        F.four(template, term, "items")(lambda step: fn(step) if mine(step) else False)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def given(step):
    """A Given of the shop, its batches and the message: read from the scenario's texts at the When (`world`)."""
    return None


for _kind in KINDS:
    first("GivenK", _kind)(given)
for _term in ("has", "holds", "mention", "work", "record"):
    first("GivenDoes", _term)(given)
for _term in ("has", "holds"):
    first("GivenDoesNot", _term)(given)


def _found(step, pattern):
    return [m for text in W.scenario_texts(step) for m in re.findall(pattern, text)]


def _context(step, name, number, items):
    """The bounded context in the folder `name`: its index file, the items and, with any, the batch that holds them."""
    root = step.repo / name
    index = layout.default(root).index
    index.parent.mkdir(parents=True, exist_ok=True)
    index.write_text("---\nid: bounded-context/ex.com/prod/%s\n---\n# %s\n" % (name, name))
    backlog = layout.located(root).backlog
    backlog.mkdir(parents=True, exist_ok=True)
    for item, title in items:
        found = backlog_items.Item(item, "item/ex.com/prod/%s/%s" % (name, item), title, "shaped", "own")
        (backlog / ("%s.md" % item)).write_text(backlog_items.render(found))
    if items:
        batch = "batch-%d" % number
        tasks = [batch_plan.Task("t%d" % at, item, "pending", "%s-%s" % (batch, item))
                 for at, (item, _) in enumerate(items, 1)]
        plan = root / batch_plan.rel_of(root, batch)
        plan.parent.mkdir(parents=True, exist_ok=True)
        plan.write_text(batch_plan.render(batch_plan.Batch(batch, "batch/ex.com/prod/%s/%s" % (name, batch), "building",
                                                           "main", "0" * 40, batch, None, tasks)))


@first("WhenRuns", "`work display`")
def displays(step):
    """The shop written, then `work display --message` run where the session works."""
    batch = _found(step, r"batch mention \w+ mentions the batch (\w+)$")[0]
    number = int(re.sub(r"\D", "", batch))
    held = {folder: [(B.ident(i), "Title of %s" % i) for i in _found(step, r"the batch %s holds the item (\w+)$" % b)]
            for folder, b in _found(step, r"the context folder (\w+) holds the batch (\w+)$")}
    folders = sorted(set(_found(step, r"^(?:a|another) context folder (\w+)$")))
    record = (_found(step, r"^a record context (\w+)$") or ["elsewhere"])[0]
    for folder in folders:
        _context(step, folder, number, held.get(folder, []))
    _context(step, record, number, [(item, "Another title") for item in OTHERS])
    named = dict(_found(step, r"the context folder (\w+) has the context name (\w+)$"))
    entries = {NAMES[named[f]] if f in named else f: f for f in folders + [record]}
    shop_layout.file(step.repo).write_text(shop_layout.render(entries, record=record))
    context = _found(step, r"the batch mention \w+ has the context name (\w+)$")
    said = "See %sbatch-%d for it." % ("%s's " % NAMES[context[0]] if context else "", number)
    at = _found(step, r"works in the context folder (\w+)$")
    in_shop = _found(step, r"works in the shop folder (\w+)$")
    step.context["mention"] = {"said": said, "number": number, "held": held}
    step.context["head"] = W.init(step.repo)
    step.context["result"] = step.run("work", "display", "--message", said,
                                      cwd=step.repo if in_shop else step.repo / (at or [record])[0])


def _printed(step):
    done = step.context["result"]
    assert done.returncode == 0, done.stderr
    return done.stdout.rstrip("\n")


@first("ThenPrints", "`work`")
@first("ThenPrintsNot", "`work`")
def printed(step):
    """The message (its words and its batch mention kept), the item id beside the batch's, the number of the items its
    batch holds; not the title."""
    out, mention = _printed(step), step.context["mention"]
    kind, name = F.parts(step)[-1]
    if " number of items " in step.text:
        items = next(iter(mention["held"].values()))
        assert "batch-%d (%d items: " % (mention["number"], len(items)) in out, (step.text, out)
    elif kind == "message":
        assert out.startswith(mention["said"].split(" for it.")[0]) and out.endswith(" for it."), (step.text, out)
    elif kind == "item id":
        item = _found(step, r"the item (\w+) has the item id %s$" % name)[0]
        assert re.search(r"\(.*\b%s\b.*\)" % B.ident(item), out), (step.text, out)
        assert not any(other in out for other in OTHERS), (step.text, out)
    else:
        assert kind == "title" and step.template == "ThenPrintsNot", step.text
        assert "Title of" not in out and "Another title" not in out, (step.text, out)


@first("ThenDoesNot", "change")
def unchanged(step):
    """The message printed as written."""
    assert _printed(step) == step.context["mention"]["said"], (step.text, _printed(step))
