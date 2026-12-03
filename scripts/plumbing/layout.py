"""Where a bounded context keeps its parts (decision 0165, b1021, shop r14-r17): its context folder, the nearest folder
at or above where a request starts, and no higher than the top level of its git repository (b1030), that holds a
layout file (`context.toml`) or an index file (`spec/index.md`), else the folder the request starts in
(`context_folder`, `root_option`: the folder every entry point's `--root` defaults to); and its layout (`located`),
the folders its layout file names, each entry optional, the default layout's for each entry it leaves out and for a
context folder that holds no layout file. A layout file out of the layout file form (TOML in UTF-8 whose optional
`spec`, `features`, `tests` and `shop` are each a relative folder and `code` a list of relative folders, and nothing
else) is refused naming it. Standard library and the plumbing's shop_refused."""
import os
from dataclasses import dataclass
from pathlib import Path

from plumbing.shop_refused import Refused

FILE = "context.toml"
DEFAULT = {"spec": "spec", "features": "features", "tests": "tests", "code": ["scripts"], "shop": ".shop"}
FOLDERS = ("spec", "features", "tests", "shop")
FORM = ("TOML in UTF-8 whose optional spec, features, tests and shop are each a folder and code a list of folders, "
        "relative to the context folder")
REASON = "layout file not in the layout file form"


@dataclass(frozen=True)
class Layout:
    """The folders of a bounded context, each a path in its context folder."""
    folder: Path
    spec: Path
    features: Path
    tests: Path
    code: tuple
    shop: Path

    @property
    def index(self):
        return self.spec / "index.md"

    @property
    def capabilities(self):
        return self.spec / "capabilities"

    @property
    def decisions(self):
        return self.spec / "decisions"

    @property
    def backlog(self):
        return self.shop / "backlog"

    @property
    def batches(self):
        return self.shop / "batches"

    @property
    def records(self):
        return self.shop / "records"

    def shown(self):
        """{entry: its path as text}, `code` a list, in the order of the layout file form."""
        return {"spec": str(self.spec), "features": str(self.features), "tests": str(self.tests),
                "code": [str(p) for p in self.code], "shop": str(self.shop)}


def holds_context(folder):
    folder = Path(folder)
    return (folder / FILE).is_file() or (folder / DEFAULT["spec"] / "index.md").is_file()


def found(start):
    """The nearest folder at or above `start`, and no higher than the top level of its git repository (the folder
    that holds `.git`), that holds a layout file or an index file, else None (shop r17)."""
    here = Path(start).resolve()
    for folder in (here, *here.parents):
        if holds_context(folder):
            return folder
        if (folder / ".git").exists():
            return None
    return None


def context_folder(start=None):
    """The context folder of a request that starts in `start` (default: the current directory), else `start` itself."""
    start = Path(start if start is not None else os.getcwd())
    return found(start) or start


def root_option():
    """The default of an entry point's `--root`: the context folder from the current directory, as a path relative to
    it (`.` when the request starts in the context folder)."""
    here = os.getcwd()
    return os.path.relpath(context_folder(here), here)


def refused(path, why):
    return Refused("{names} is not in the layout file form (%s): %s" % (FORM, why), reason=REASON,
                   names=["layout file:%s" % path])


def _entries(path):
    import tomllib  # read only of a layout file: a hook that finds a context folder runs under any python3
    try:
        data = tomllib.loads(path.read_bytes().decode("utf-8"))
    except UnicodeDecodeError:
        raise refused(path, "it is not UTF-8") from None
    except tomllib.TOMLDecodeError as why:
        raise refused(path, "it is not TOML: %s" % why) from None
    other = sorted(set(data) - set(DEFAULT))
    if other:
        raise refused(path, "it has no entry %s" % ", ".join(other))
    for key in FOLDERS:
        if key in data and not _relative(data[key]):
            raise refused(path, "%s is not a relative folder" % key)
    if "code" in data and not (isinstance(data["code"], list) and data["code"] and all(map(_relative, data["code"]))):
        raise refused(path, "code is not a list of relative folders")
    return data


def _relative(value):
    return isinstance(value, str) and value.strip() != "" and not Path(value).is_absolute()


def located(folder):
    """The layout of the bounded context kept in the context folder `folder`: its layout file's, the default layout's
    for every entry the file leaves out or when the folder holds none; refused naming a layout file out of its form."""
    folder = Path(folder)
    path = folder / FILE
    data = dict(DEFAULT, **(_entries(path) if path.is_file() else {}))
    return Layout(folder, *(folder / data[key] for key in ("spec", "features", "tests")),
                  tuple(folder / p for p in data["code"]), folder / data["shop"])


def of(root=None):
    """The layout of the context folder of a request that starts in `root`."""
    return located(context_folder(root))
