"""The person's go-ahead at the opening of a batch (batches r492-r498, i1632, i1687, i1691; decisions 0213, 0219). The go-ahead of an
item is backlog_handlers_go_ahead's Given.

Just before `work batch start` runs (batches_world's `ON_START`): every ready item of the backlog is given the go-ahead
(`go_ahead: granted`, the setup the lines on a built ready item take, i1632) unless the scenario speaks of its
go-ahead, so that what the scenario says of it alone decides whether the gate lets it in. The Thens of an item
allocated, not allocated and named are the batches' own."""
import re
import sys

from plumbing import layout

B, T = sys.modules["shop_backlog_world"], sys.modules["shop_batches_world"]


def spoken(step):
    """The scenario's items whose go-ahead a Given says, or what transaction they serve (i1691)."""
    texts = " ".join(sys.modules["shop_work_queue_world"].scenario_texts(step))
    found = re.findall(r"\bthe go-ahead of the item (i\d+)\b|\bthe item (i\d+) serves\b", texts)
    return {said or serving for said, serving in found}


def granted(step):
    """Each ready item file with no `go_ahead:` given the go-ahead, but an item the scenario speaks of."""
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
