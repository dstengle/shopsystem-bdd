"""The person's go-ahead at the opening of a batch (batches r478-r484, i1632; decision 0213). `the mark of the product
feature p1 is `marked`` is kept beside backlog_handlers_feature's product features (`feature-p<n>`), and `the item i1
moves forward no product feature` writes the item with no `feature:`; the go-ahead of an item and the product feature
it moves forward are backlog_handlers_go_ahead's and backlog_handlers_feature's Givens.

Just before `work batch start` runs (batches_world's `ON_START`): the product file is written with each product
feature the Givens bring in and the mark a Given gives it, and every ready item of the backlog is given the go-ahead
(`go_ahead: granted`, the setup the lines on a built ready item take, i1632) unless the scenario speaks of its
go-ahead or of a product feature it moves forward, so that what the scenario says of those alone decides whether the
gate lets it in. The Thens of an item allocated, not allocated and named are the batches' own."""
import re
import sys

from plumbing import layout

F = sys.modules["shop_world_four"]
four = F.four
B, T = sys.modules["shop_backlog_world"], sys.modules["shop_batches_world"]
STATEMENT = "When a change is wanted, the developer wants it specified, so they can build it."
JOB = "keep-notes"


def marks(step):
    return step.context.setdefault("product feature marks", {})


@four("GivenK_A", "product feature", "batches")
def given_mark(step):
    """`the mark of the product feature p1 is `marked``: the product feature written with that mark."""
    if step.attribute != "mark":
        return False
    marks(step)[step.names[0]] = B.bare(step.values[0])


@four("GivenDoes", "moves forward", "batches")
@four("GivenDoes", "move forward", "batches")
def moves_none(step):
    """`the item i1 moves forward no product feature`: its file has no `feature:`."""
    if not step.text.endswith(" no product feature"):
        return False
    B.write_item(step, re.match(r"the item (i\d+)", step.text).group(1), feature=None)


def spoken(step):
    """The scenario's items whose go-ahead or product feature a Given says."""
    texts = " ".join(sys.modules["shop_work_queue_world"].scenario_texts(step))
    return set(re.findall(r"\bthe go-ahead of the item (i\d+)\b", texts)) | set(
        re.findall(r"\bthe item (i\d+) (?:moves|does not move) forward\b", texts))


def product(step):
    """The product file with each product feature the Givens bring in, held and marked as they say."""
    found = step.context.get("product features")
    if not found:
        return
    import product_store
    features = {"feature-%s" % n: {"serves": [JOB], "use_cases": ["backlog.place feature"], "queries": [],
                                   **({"mark": marks(step)[n]} if n in marks(step) else {})}
                for n in found["held"] if n not in found["outside"]}
    kept = {"id": "example.org", "actors": ["the developer"], "features": features,
            "jobs": {JOB: {"actors": ["the developer"], "statement": STATEMENT, "needs": []}}}
    path = layout.located(step.repo).product
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(product_store.render(kept), encoding="utf-8")


def granted(step):
    """Each ready item file with no `go_ahead:` given the go-ahead, but an item the scenario speaks of."""
    product(step)
    said = {B.ident(n) for n in spoken(step)}
    for path in sorted(layout.located(step.repo).backlog.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        head = text.split("\n---\n", 1)[0]
        ready = re.search(r"^status: ready$", head, re.MULTILINE)
        if path.stem in said or not ready or re.search(r"^go_ahead:", head, re.MULTILINE):
            continue
        path.write_text(text.replace("\n---\n", "\ngo_ahead: granted\n---\n", 1), encoding="utf-8")


if granted not in T.ON_START:
    T.ON_START.append(granted)
