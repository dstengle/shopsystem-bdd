"""The 0.47.0 upgrade step "kinds" (b928, upgrades r53): each design-decision, capability (`spec/universal.md` among
them), vocabulary file and index file whose frontmatter says no kind its file form names (model_forms' `FRONTMATTER`)
is written with the form's kind after its `id:`, nothing else of it changed. One that says such a kind already is kept,
as is a file with no frontmatter. No model file is written: the 0.46.0 step gave each its kind. An adapter spec's
index, which says `kind: adapter` (model_adapter), is no index file of a bounded context and is kept."""
from pathlib import Path

import model_adapter
import model_forms
from model_parse import decision_files
from plumbing.frontmatter import frontmatter

from upgrades.migrate_upgrade_ids import Changes

NAME = "kinds"


def with_kind(text, form):
    """`text` with the kind of the file form `form` in its frontmatter, or `text` when it says a kind of the form
    already or has no frontmatter."""
    data, _ = frontmatter(text)
    if not data or data.get("kind") in model_forms.FRONTMATTER[form].kinds:
        return text
    head, rest = text[4:].split("\n---", 1)
    row = "kind: %s" % model_forms.kind_of(form)
    rows = head.split("\n")
    at = next((i for i, r in enumerate(rows) if r.startswith("kind:")), None)
    if at is not None:
        rows[at] = row
    else:
        rows.insert(next((i + 1 for i, r in enumerate(rows) if r.startswith("id:")), 0), row)
    return "---\n" + "\n".join(rows) + "\n---" + rest


def _files(root):
    """(path, the name of its file form) of each file the step reads."""
    spec = root / "spec"
    found = [(path, "design-decision") for path in decision_files(root)]
    found += [(path, "capability") for path in sorted((spec / "capabilities").glob("*.md"))]
    found += [(path, "vocabulary term") for path in sorted((spec / "vocabulary").glob("*.md"))]
    found += [(spec / "universal.md", "universal conditions file"), (spec / "index.md", "index file")]
    return [(path, form) for path, form in found if path.is_file()]


def plan(root):
    root = Path(root)
    changes = Changes()
    changes.notes = []
    for path, form in _files(root):
        text = path.read_text()
        if form == "index file" and frontmatter(text)[0].get("kind") == model_adapter.KIND:
            continue
        written = with_kind(text, form)
        if written != text:
            changes.texts[path.relative_to(root).as_posix()] = written
    return changes
