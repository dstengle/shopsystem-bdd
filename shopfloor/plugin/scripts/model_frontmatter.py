"""The frontmatter of a bounded context's files in `spec check` (b930, checking r177-r179): each file of a file form
with frontmatter (model_forms' `FRONTMATTER`) is read at the form's path and held to the form. It is a file problem when its
`kind:` is none the form names (the kind form), when its `id:` is missing, has no slash or is of a type that is not its
kind's (the id type form) and when a field the form requires is not in it (the frontmatter form), the field's value
read by no check here. A kind and an id type problem name `shop migrate upgrade` and, for a repository where no step is
pending, what to write by hand (b998: one text in every repository); a missing field, which no upgrade writes, names
neither.

A `<n>` and a `<k>` of a form's path are digits only, so a side file beside numbered ones (`.shop/quotes/README.md`) is
of no form; a file of `spec/` is checked whatever its name, as its readers read every `.md` there.

Out of the check: a file with no frontmatter; a record, whose kind and id `read_records` reads and which is never
edited once committed, so its forms in the table are the writers' only (`RECORDS`); and an adapter spec's index, which
says `kind: adapter` and is checked by model_adapter under the adapter spec's own root. A design-decision's `tier:`
is no field its form requires: a decision in force without one is `w_untiered`'s, a superseded or rejected one needs
none."""
import re
from pathlib import Path

import model_adapter
import model_forms
import model_retired
import spec_modules
from model_parse import decision_files, frontmatter

RECORDS = ("record", "batch measurement", "design record folder", "plan record folder")
NUMBERS = ("<n>", "<k>")     # the parts of a form's path that are digits only
UPGRADE = ("shop migrate upgrade brings a repository of an older release to its form; where no upgrade step is pending, "
           "or it is still so after it, write %s by hand")


def _paths(root, form):
    """The paths of the files of the form: its path pattern's, a decision's and a model file's by their own readers."""
    if form.name == "design-decision":
        return decision_files(root)
    if form.name == "domain model module":
        return spec_modules.files(root)
    if "<" not in form.path:
        return [root / form.path]
    named = re.compile("".join("[0-9]+" if part in NUMBERS else "[^/]+" if part.startswith("<") else re.escape(part)
                               for part in re.split("(<[^>]*>)", form.path)))
    return sorted(path for path in root.glob(re.sub(r"<[^>]*>", "*", form.path))
                  if named.fullmatch(path.relative_to(root).as_posix()))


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
        out.append("%s; a file of the form %s says kind: %s; %s"
                   % ("no kind:" if kind is None else "kind %r" % kind, form, " or ".join(head.kinds),
                      UPGRADE % " or ".join("kind: %s" % each for each in head.kinds)))
    ident, types = data.get("id"), sorted({head.kinds[kind]} if kind in head.kinds else set(head.kinds.values()))
    before, slash, _ = str(ident).partition("/")
    if not slash or before not in types:
        out.append("%s; a file of the form %s has an id of the type %s, written before its first slash; %s"
                   % ("no id:" if ident is None else "id %r" % ident, form, " or ".join(types),
                      UPGRADE % "the id in its type"))
    out += ["no %s:; a file of the form %s has one" % (field, form) for field in head.required if field not in data]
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
            out += ["%s: %s" % (path.relative_to(root).as_posix(), said) for said in wrong(form.name, data)]
    return out + model_retired.problems(root)      # a retired capability's own fields (b101)
