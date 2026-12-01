"""The frontmatter of a bounded context's files in `spec check` (b930, checking r177-r179): each file of a file form
with frontmatter (model_forms' `FRONTMATTER`) is read at the form's path and held to the form. It is a file problem when its
`kind:` is none the form names (the kind form).

Out of the check: a file with no frontmatter; a record, whose kind and id `read_records` reads and which is never
edited once committed, so its forms in the table are the writers' only (`RECORDS`); an adapter spec's index, which says
`kind: adapter` and is of no file form (model_adapter)."""
import re
from pathlib import Path

import model_adapter
import model_forms
import spec_modules
from model_parse import decision_files, frontmatter

RECORDS = ("record", "batch measurement", "design record folder", "plan record folder")
UPGRADE = "shop migrate upgrade brings a repository of an older release to its form"


def _paths(root, form):
    """The paths of the files of the form: its path pattern's, a decision's and a model file's by their own readers."""
    if form.name == "design-decision":
        return decision_files(root)
    if form.name == "domain model module":
        return spec_modules.files(root)
    if "<" not in form.path:
        return [root / form.path]
    return sorted(root.glob(re.sub(r"<[^>]*>", "*", form.path)))


def _read(path):
    """The frontmatter of the file at `path`, empty when it has none or is not there (opened, never statted: the
    readiness bar bounds the stats of a spec's file)."""
    try:
        return frontmatter(path.read_text())[0]
    except FileNotFoundError:
        return {}


def wrong(form, data):
    """What the frontmatter `data` of a file of the form named `form` lacks of the form, each in words."""
    head, kind = model_forms.FRONTMATTER[form], data.get("kind")
    kind, out = kind if kind is None else str(kind), []
    if kind not in head.kinds:
        out.append("%s; a file of the form %s says kind: %s"
                   % ("no kind:" if kind is None else "kind %r" % kind, form, " or ".join(head.kinds)))
    return out


def problems(root):
    """A file problem for each thing a file's frontmatter lacks of its form (the module's doc)."""
    root, out = Path(root), []
    for form in model_forms.FORMS:
        if form.name not in model_forms.FRONTMATTER or form.name in RECORDS:
            continue
        for path in _paths(root, form):
            data = _read(path)
            if not data or form.name == "index file" and data.get("kind") == model_adapter.KIND:
                continue
            out += ["%s: %s; %s" % (path.relative_to(root).as_posix(), said, UPGRADE) for said in wrong(form.name, data)]
    return out
