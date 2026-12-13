"""What the pages show of the Python files (capability pages, i1538): `code(writer)`, the lines of a Python file with
their numbers, beside each passage a link for each item its last commits cite, and `changed(writer, items, whose)`, on
the page of an item or of a requirement it brought a link for each Python file its commits changed, folded when many. `writer` is the page's
(spec_page_html), which notes each link it writes; what git says is spec_code_files'."""
import html
from itertools import groupby

from spec_code_files import FILE
from spec_pages import Artifact

FOLD = 12       # the most Python files an item's page shows unfolded
STYLE = """
body:has(.code){max-width:none}.scrolled{overflow:auto;max-height:85vh}
.code{display:table;margin:0;font:.85rem/1.5 ui-monospace,monospace}.code td{white-space:pre;border-width:1px 0}
.code .at{color:#888;text-align:right;user-select:none}.code .by span{position:sticky;top:.25rem}"""


def passages(shop, name, count):
    """[(the first line, the last line, the items)] of the `count` lines of the Python file `name`: lines one after
    another, as many as can be, whose last commits cite the same items of the shop, or none."""
    citing = shop.code.citing(name)
    held = {item: found for items in citing.values() for item in items
            if (found := shop.readable(item)) and found.kind == "item"}
    by = {line: [held[item] for item in citing.get(line, ()) if item in held] for line in range(1, count + 1)}
    runs = [list(run) for _, run in groupby(by, key=lambda line: {item.name for item in by[line]})]
    return [(run[0], run[-1], by[run[0]]) for run in runs]


def code(writer):
    """The HTML of a Python file's lines, a row for each passage, in a box of its own that scrolls both ways (i1579):
    wide lines do not widen the page, and the links beside a passage stay in sight."""
    name, lines = writer.page.artifact.name, writer.page.artifact.text.split("\n")
    lines = lines if lines[-1] else lines[:-1]
    rows = []
    for first, last, items in passages(writer.shop, name, len(lines)):
        links = ['<span title="%s">%s</span>' % (
            html.escape(item.title), writer.link(item.name, item, marks={"first": first, "last": last}))
            for item in items]
        rows.append('<tr><td class="by">%s</td><td class="at">%s</td><td>%s</td></tr>' % (
            " ".join(links), "\n".join(map(str, range(first, last + 1))), html.escape("\n".join(lines[first - 1:last]))))
    return '<div class="scrolled">\n<table class="code">\n%s\n</table>\n</div>' % "\n".join(rows)


def changed(writer, items, whose):
    """The HTML that links each Python file the commits of `items` changed, `whose` commits said in its heading; nothing
    when there is none."""
    names = sorted({name for item in items for name in writer.shop.code.changed(item.name)})
    if not names:
        return ""
    shown = "<ul>\n%s\n</ul>" % "\n".join(
        "<li>%s</li>" % writer.link(name, Artifact(name, FILE, name, "")) for name in names)
    if len(names) > FOLD:
        shown = "<details><summary>%d Python files</summary>\n%s\n</details>" % (len(names), shown)
    return '<section class="files">\n<h2>Python files %s commits changed</h2>\n%s\n</section>' % (
        html.escape(whose), shown)
