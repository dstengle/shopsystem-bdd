"""The notes of an item's page (i1731, pages r90): each line under the item's `## Notes` an entry of its own, in the
order it is written, never one paragraph of every note run together; a list, a table, a fence or a quoted passage
there an entry as a whole. `blocks(writer, body, holds)` gives the HTML of an item's body so, and notes each entry's
text in the page's `notes`, for `--json`; of any other artifact, the body as spec_page_html writes it."""
import spec_page_html as H

NOTES = "## Notes"


def section(body):
    """(the line of the item's `## Notes` heading, the line of the heading after it or the end), or None."""
    heads = H.Writer.headings(body)
    for n, (at, level) in enumerate(heads):
        if body[at].rstrip() == NOTES:
            later = [line for line, deep in heads[n + 1:] if deep <= level]
            return at, later[0] if later else len(body)
    return None


def entries(lines):
    """The lines of each note of the lines under `## Notes`, in order."""
    out, at = [], 0
    while at < len(lines):
        if not lines[at].strip():
            at += 1
            continue
        kind, end = H.starts(lines, at), at + 1
        if kind == "fence":
            mark = H.FENCE.match(lines[at]).group(1)
            while end < len(lines) and not (lines[end].startswith(mark) and not lines[end].strip("` ")):
                end += 1
            end = min(end + 1, len(lines))
        elif kind is not None and kind != "head":
            while end < len(lines) and lines[end].strip() and (lines[end][:1] in " \t>|" or H.starts(lines, end)
                                                               in (kind, None)):
                end += 1
        out.append(lines[at:end])
        at = end
    return out


def blocks(writer, body, holds):
    """The HTML of the body of the page's artifact, an item's notes each an entry of its own."""
    found = section(body) if writer.page.artifact.kind == "item" else None
    if found is None:
        return writer.blocks(body, holds)
    start, end = found
    notes = entries(body[start + 1:end])
    writer.page.told["notes"] = [{"text": "\n".join(lines)} for lines in notes]
    shown = [writer.blocks(body[:start + 1], {k: v for k, v in holds.items() if k < start})]
    for n, lines in enumerate(notes):
        writer.later = "\n".join(line for note in notes[n + 1:] for line in note)     # what makes a number of it old
        shown.append('<p class="note">%s</p>' % writer.inline(lines[0]) if H.starts(lines, 0) is None else
                     '<div class="note">\n%s\n</div>' % writer.blocks(lines))
    shown.append(writer.blocks(body[end:], {k - end: v for k, v in holds.items() if k >= end}))
    return "\n".join(part for part in shown if part)
