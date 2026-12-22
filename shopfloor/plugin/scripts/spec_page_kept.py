"""What the pages keep on disk from one start of their server to the next (i1890), for the reads that take seconds in a
large shop: `read(root, what, by)` gives what was kept of the shop of `root` under the name `what`, or None, and
`write(root, what, by, data)` keeps it, JSON data alone. It is under `${XDG_CACHE_HOME:-~/.cache}/shopsystem-bdd/pages/`,
a folder for each shop, never in the shop. `by` is the modules whose code made the data: once one of them changes, what
was kept is passed over. A file is written by a rename, so that servers side by side read a whole one or none; a cache
that cannot be written or read is passed over, never an error. A shop kept for the first time takes out what is kept of
the shops that are gone."""
import functools
import hashlib
import json
import os
import shutil
import tempfile
from pathlib import Path

from plumbing import plugin_home

SHOP = "shop"       # the file of a shop's folder that says which shop it is of


def _base():
    return Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "shopsystem-bdd" / "pages"


def _folder(root):
    return _base() / hashlib.sha256(os.fsencode(Path(root).resolve())).hexdigest()[:32]


@functools.lru_cache(maxsize=None)
def _made_by(by):
    """What tells one state of the code of the modules `by` from another."""
    return hashlib.sha256(b"\0".join(plugin_home.script(name).read_bytes() for name in by)).hexdigest()


def read(root, what, by):
    try:
        kept = json.loads((_folder(root) / (what + ".json")).read_text(encoding="ascii"))
        return kept["data"] if kept["by"] == _made_by(by) else None
    except (OSError, ValueError, KeyError, TypeError):
        return None


def write(root, what, by, data):
    folder, tmp = _folder(root), None
    try:
        if not folder.is_dir():
            _sweep()
            folder.mkdir(parents=True)
            (folder / SHOP).write_bytes(os.fsencode(Path(root).resolve()))
        said = json.dumps({"by": _made_by(by), "data": data}, separators=(",", ":"))
        fd, tmp = tempfile.mkstemp(dir=folder, prefix=".tmp-")
        with os.fdopen(fd, "w", encoding="ascii") as out:
            out.write(said)
        os.replace(tmp, folder / (what + ".json"))
    except OSError:
        if tmp is not None:
            Path(tmp).unlink(missing_ok=True)


def _sweep():
    """Takes out the folder of each shop that is no longer there."""
    for said in _base().glob("*/" + SHOP):
        try:
            gone = not Path(os.fsdecode(said.read_bytes())).is_dir()
        except OSError:
            continue
        if gone:
            shutil.rmtree(said.parent, ignore_errors=True)
