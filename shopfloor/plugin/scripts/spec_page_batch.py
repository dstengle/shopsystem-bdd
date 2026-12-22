"""What the page of a batch says beside its text (capability pages, i1625), for `--json`: `tell(writer, body)` notes in the
page's `told` its stages (`STAGES`) and what happens next in plain words (`NEXT`), each item of its tasks with its title
and its status, and each item that waits on the person (`needs-input`) with every question on it (`questions`), or
`nothing waits on the person` (`NOTHING_WAITS`); `writer`, the page's (spec_page_html), notes the link of each item. The
front end draws the page from its data (spec_page_artifact_data, i1846)."""
import re

STAGES = ("building", "in-review", "awaiting-merge", "merged")
NEXT = {"building": "Its tasks are being built; once they are, its change is reviewed.",
        "in-review": "Its change is being reviewed; once it is clean, its pull request waits for the person to merge it.",
        "awaiting-merge": "Its pull request waits for the person to merge it.",
        "merged": "Nothing: it is merged and its items are delivered.",
        "abandoned": "Nothing: it was abandoned and its items went back to the backlog."}
NOTHING_WAITS = "nothing waits on the person"
WAITS = "needs-input"
TASK = re.compile(r"^\|\s*t\d+\s*\|\s*([^|\s]+)\s*\|")
BULLET = re.compile(r"^\s*(?:[-*]|\d+[.)]) +")


def names(body):
    """The item of each task of the batch's `## Tasks` table, once each, in the order of its tasks."""
    return list(dict.fromkeys(found.group(1) for line in body for found in [TASK.match(line)] if found))


def questions(item):
    """Each question under the item's `## Question`: each paragraph of it, and each entry of a list in it."""
    out, said, inside = [], [], False
    for line in [*item.text.splitlines(), "## end"]:
        entry = BULLET.match(line)
        if said and (line.startswith("## ") or not line.strip() or entry):
            out, said = out + [" ".join(said)], []
        if line.startswith("## "):
            inside = line[3:].strip() == "Question"
        elif inside and line.strip():
            said.append(line[entry.end():].strip() if entry else line.strip())
    return out


def asked(artifact):
    """The questions on `artifact` where it is an item that waits on the person; none of any other."""
    return questions(artifact) if artifact and artifact.kind == "item" and artifact.status == WAITS else []


def tell(writer, body):
    """What the page of the batch says of its stage, its items and what waits on the person, noted with its links."""
    found = [(name, writer.shop.readable(name)) for name in names(body)]
    items = [(name, item if item and item.kind == "item" else None) for name, item in found]
    waits = [(name, item) for name, item in items if item and item.status == WAITS]
    writer.page.told.update(
        stages=list(STAGES), next=NEXT.get(writer.page.artifact.status, "unknown"),
        items=[{"name": name, "title": item and item.shown, "status": item and item.status} for name, item in items],
        waiting=[{"name": name, "questions": asked(item)} for name, item in waits],
        nothing_waits=None if waits else NOTHING_WAITS)
    for name, item in items:
        if item:
            writer.link(name, item)
            for question in asked(item):
                writer.inline(question)
