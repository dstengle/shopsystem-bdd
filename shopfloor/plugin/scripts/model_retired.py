"""A retired capability in `spec check` (b101, checking r185-r188): a capability's frontmatter says `status: retired`
when its behaviour is no longer the context's, `retired_by: design-decision/<slug>` (or the decision's full id) the
design-decision that retires it, and `replaced_by: [<capability>, ...]` the capabilities that take its behaviour.

A file problem of the capability's file when it is retired and its `retired_by:` names no design-decision of
`spec/decisions/` (matched by the id's last segment, as readiness_bar's `rested_on` matches one), naming the
capability; for each live requirement a retired capability holds, naming the requirement `<cap>#r<n>`; and for each
capability its `replaced_by:` names that the specification does not hold, naming the capability whose file says it.
Read by model_frontmatter's `problems`."""
from pathlib import Path

import model_decisions
import spec_read
from model_parse import frontmatter
from plumbing import layout
from spec_read_ungrouped import WRITES

RETIRED = "retired"


def slug(ref):
    """The last segment of a design-decision's id or reference."""
    return str(ref).strip().rstrip("/").rsplit("/", 1)[-1]


def decision_slugs(root):
    """The last segment of the id of each design-decision of the specification."""
    return {slug(d.ident) for d in model_decisions.decisions(root)}


def live(path):
    """The ids `<cap>#r<n>` of the live requirements the capability file at `path` holds, in file order."""
    return ["%s#%s" % (path.stem, m.group(1)) for _, line in spec_read.numbered(path.read_text(), "Behaviour")
            for m in [WRITES.match(line)] if m]


def _listed(value):
    if value in (None, ""):
        return []
    return [str(v).strip() for v in (value if isinstance(value, list) else [value]) if str(v).strip()]


def problems(root):
    """A file problem for each retired capability with no design-decision or a live requirement, and for each
    capability a `replaced_by:` names that the specification does not hold (the module's doc)."""
    root, out = Path(root), []
    lay = layout.located(root)
    paths = sorted(lay.capabilities.glob("*.md"))
    held, slugs = {p.stem for p in paths}, None
    for path in paths:
        data = frontmatter(path.read_text())[0]
        rel, name = lay.relative(path), path.stem
        if str(data.get("status") or "").strip() == RETIRED:
            slugs = decision_slugs(root) if slugs is None else slugs
            by = data.get("retired_by")
            if not by or slug(by) not in slugs:
                out.append("%s: the retired capability %s names no design-decision that retires it; write "
                           "retired_by: design-decision/<slug> of a decision of the specification" % (rel, name))
            out += ["%s: the retired capability %s holds the live requirement %s; a retired capability holds only "
                    "retired ids" % (rel, name, ident) for ident in live(path)]
        out += ["%s: the capability %s is replaced by %s, which the specification does not hold"
                % (rel, name, other) for other in _listed(data.get("replaced_by")) if other not in held]
    return out
