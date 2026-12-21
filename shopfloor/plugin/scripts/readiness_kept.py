"""The readiness bar's result of one laid state, (reasons, warnings), kept on disk (i1814), so that the check `work ready`
or a warming made of an item is read by the pick while the base and the item are unchanged. Kept under readiness_before's
folder as `kept/<key>.json`, the key everything it reads (`key`): what readiness_before's key reads of the copy before the
items are laid (its `spec/` and construct catalogue, the plugin's scripts and grammar, the tools) and the name and
requirement lines of each item laid, in order. The copy's own path is written as a placeholder. A result that cannot be
written or read is computed again, never an error; one that says L0, which the solver gives too when a loaded machine
stops it at its time limit, is never kept. The tests of the `check` decisions are no part of it: they are run each time."""
import hashlib
import json
import os
import tempfile
from pathlib import Path

import readiness_before
from backlog_section import SECTION

VERSION = 1


def _base():
    return readiness_before._base() / "kept"


def key(copy, items):
    """The name of the result of `items` laid on the copy at `copy`, which holds none of them yet."""
    laid = [[i.name, i.sections.get(SECTION, "")] for i in items]
    return hashlib.sha256(json.dumps([VERSION, readiness_before.key(copy), laid]).encode()).hexdigest()


def get(copy, digest):
    """(reasons, warnings) kept under `digest`, or None."""
    try:
        data = json.loads((_base() / ("%s.json" % digest)).read_text())
        return tuple([str(readiness_before._in(said, str(copy))) for said in data[k]] for k in ("reasons", "warnings"))
    except (OSError, ValueError, KeyError, TypeError):
        return None


def put(copy, digest, reasons, warnings):
    base, tmp = _base(), None
    if any(said.startswith("L0") for said in reasons):
        return
    try:
        base.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=base, prefix=".tmp-")
        with os.fdopen(fd, "w") as out:
            json.dump({"reasons": readiness_before._out(reasons, str(copy)),
                       "warnings": readiness_before._out(warnings, str(copy))}, out, ensure_ascii=False)
        os.replace(tmp, base / ("%s.json" % digest))
    except (OSError, TypeError, ValueError):
        if tmp is not None:
            Path(tmp).unlink(missing_ok=True)


def result(copy, items, compute):
    """(reasons, warnings) of `items` laid on the copy: kept, else `compute()` and kept, by one process at a time."""
    digest = key(copy, items)
    found = get(copy, digest)
    if found is None:
        with readiness_before.locked(_base(), digest):
            found = get(copy, digest)       # kept by the process waited for
            if found is None:
                found = compute()
                put(copy, digest, *found)
    return found
