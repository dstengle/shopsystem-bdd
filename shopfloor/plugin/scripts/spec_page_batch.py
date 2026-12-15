"""What the page of a batch shows beside its text (capability pages, i1625): `main(writer, head, body)`, its fields, then
its status among the stages a batch goes through (`STAGES`) and what happens next in plain words (`NEXT`), each item of
its tasks a link with its title, its status and the product feature it moves forward (`feature:`), and each item that
waits on the person (`needs-input`) with every question on it (`questions`), or `nothing waits on the person`
(`NOTHING_WAITS`); its plan's text last. `writer` is the page's (spec_page_html), which notes each link it writes; what
the page says is noted in its `told`, for `--json`."""
import html
import re

from spec_page_shell import whole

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


def stages(status):
    """The HTML of the stages, the batch's own marked, and what happens next."""
    shown = "".join('<li%s>%s</li>' % (' class="now"' if stage == status else "", stage) for stage in STAGES)
    off = "" if status in STAGES else ' <span class="status">%s</span>' % html.escape(status or "")
    return '<ol class="stages">%s</ol>%s\n<p class="next">Next: %s</p>' % (
        shown, off, html.escape(NEXT.get(status, "unknown")))


def row(writer, name, item):
    cells = (whole(writer.link(name, item)), whole(html.escape(item.shown), False),
             '<span class="status">%s</span>' % html.escape(item.status or ""),
             html.escape(item.fields.get("feature") or "")) if item else (
                 whole(html.escape(name)), "no item of this name can be read", "", "")
    return "<tr>%s</tr>" % "".join("<td>%s</td>" % cell for cell in cells)


def waiting(writer, items):
    """The HTML of each item that waits on the person with its questions, or the words that say none does."""
    if not items:
        return '<p class="waits">%s</p>' % NOTHING_WAITS
    return "\n".join("<h3>%s %s</h3>\n<ul>%s</ul>" % (
        writer.link(name, item), html.escape(item.shown),
        "".join("<li>%s</li>" % writer.inline(q) for q in questions(item))) for name, item in items)


def main(writer, head, body):
    """The HTML of a batch's fields, its stage, its items, what waits on the person, and its text."""
    found = [(name, writer.shop.readable(name)) for name in names(body)]
    items = [(name, item if item and item.kind == "item" else None) for name, item in found]
    waits = [(name, item) for name, item in items if item and item.status == WAITS]
    status = writer.page.artifact.status
    writer.page.told.update(
        stages=list(STAGES), next=NEXT.get(status, "unknown"),
        items=[{"name": name, "title": item and item.shown, "status": item and item.status,
                "feature": item and item.fields.get("feature") or None} for name, item in items],
        waiting=[{"name": name, "questions": questions(item)} for name, item in waits],
        nothing_waits=None if waits else NOTHING_WAITS)
    table = '<table>\n<tr><th>item</th><th>title</th><th>status</th><th>product feature</th></tr>\n%s\n</table>' % (
        "\n".join(row(writer, *each) for each in items)) if items else "<p>It holds no item.</p>"
    return "\n".join([
        writer.fields(head), "<h2>Stage</h2>", stages(status), "<h2>Items</h2>", table,
        "<h2>Waits on the person</h2>", waiting(writer, waits), writer.blocks(body)])
