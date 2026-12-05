"""A measurement record of a trial on one of the plugin's examples (b1132): its id is measurement/<path>/<name> and each
of its abouts names something of <path>, where bounded-context/<path> is the id of an example under the plugin's
docs/examples/ (its spec/index.md). Such a record is that example's context's data, kept where the trial was measured:
spec check (model_work's `read_records`) reads no node of it and names it in a notice (`example_context`)."""

import re

from model_adapter import NAME
from model_parse import as_list, frontmatter
from plumbing import plugin_home

EXAMPLES = plugin_home.DOCS / "examples"


def contexts(examples=EXAMPLES):
    """The context path of each example under `examples`, read from its spec/index.md's bounded-context id."""
    found = set()
    for index in sorted(examples.glob("*/spec/index.md")):
        ident = str(frontmatter(index.read_text())[0].get("id") or "")
        head, _, rest = ident.partition("/")
        if head == "bounded-context" and rest:
            found.add(rest)
    return found


def example_context(data, own, examples=EXAMPLES):
    """The example's context path a measurement record's frontmatter `data` is the data of, else None: never this
    context's own path `own`."""
    head, _, rest = str(data.get("id") or "").partition("/")
    if data.get("kind") != "measurement" or head != "measurement":
        return None
    path, _, name = rest.rpartition("/")
    if path == own or not re.fullmatch(NAME, name) or path not in contexts(examples):
        return None
    for about in as_list(data.get("about")):
        kind, _, of = str(about).strip().partition("/")
        if not (of == path and kind == "bounded-context") and not of.startswith(path + "/"):
            return None
    return path
