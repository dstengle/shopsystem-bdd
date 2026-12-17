"""Where a bounded context keeps its parts (decision 0165, b1021, shop r14-r17): its context folder, the nearest folder
at or above where a request starts, and no higher than the top level of its git repository (b1030), that holds a
layout file (`context.toml`) or an index file (`spec/index.md`), else the folder the request starts in
(`context_folder`, `root_option`: the folder every entry point's `--root` defaults to); and its layout (`located`),
the folders its layout file names, each entry optional, the default layout's for each entry it leaves out and for a
context folder that holds no layout file. A layout file out of the layout file form (TOML in UTF-8 whose optional
`spec`, `features`, `tests` and `shop` are each a relative folder and `code` a list of relative folders, and nothing
else) is refused naming it, and a shop folder whose shop file lists context folders while it holds no bounded
context is refused naming the shop file (plumbing/shop_layout, shop r20). Standard library, the plumbing's shop_refused
and shop_layout."""
import os
from dataclasses import dataclass
from pathlib import Path

from plumbing import shop_layout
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

    @property
    def universal(self):
        return self.spec / "universal.md"

    @property
    def restated(self):
        return self.spec / "restated.json"

    @property
    def moves(self):
        return self.spec / "moves.json"

    @property
    def vocabulary(self):
        return self.spec / "vocabulary"

    @property
    def packs(self):
        return self.spec / "packs"

    @property
    def adapter_contracts(self):
        """The folder of the adapter contracts, a port's `<port>.toml` each."""
        return self.spec / "adapters"

    @property
    def adapters(self):
        """The folder of the adapter specs, each a nested context folder `<name>`."""
        return self.folder / "adapters"

    @property
    def quotes(self):
        return self.shop / "quotes"

    @property
    def requests(self):
        return self.shop / "requests"

    @property
    def directives(self):
        return self.shop / "directives"

    @property
    def handoffs(self):
        return self.shop / "handoffs"

    @property
    def epics(self):
        return self.shop / "epics"

    @property
    def work(self):
        return self.shop / "work"

    @property
    def contracts(self):
        """The folder of the published contracts, `<version>/contract.toml` each."""
        return self.shop / "contracts"

    @property
    def product(self):
        return self.shop / "product" / "product.toml"

    @property
    def mailboxes(self):    # the file mailboxes, a thread a folder in one (decision 0162, transactions, i1689)
        return self.shop / "mailboxes"

    @property
    def modules_table(self):
        return self.shop / "modules.toml"

    # the path kinds of the tracking and execution modules (b1024)
    @property
    def delivery(self):
        return self.shop / "delivery.toml"

    @property
    def contexts_file(self):
        return self.shop / "contexts.toml"

    @property
    def scratch(self):
        return self.shop / "scratch"

    @property
    def worktrees(self):
        return self.shop / "worktrees"

    @property
    def scenarios(self):
        return self.tests / "scenarios"

    @property
    def script_tests(self):
        return self.tests / "scripts"

    def scenario_test(self, name):
        """The scenario test of the capability `name`."""
        return self.scenarios / ("test_%s.py" % name.replace("-", "_"))

    def copy_spec(self, into, **options):
        """The spec folder copied into the folder `into` at its place in the layout, the layout file with it."""
        import shutil
        shutil.copytree(self.spec, Path(into) / self.relative(self.spec), **options)
        if (self.folder / FILE).is_file():
            shutil.copy2(self.folder / FILE, Path(into) / FILE)

    # the path kinds of migrate and its upgrades (b1025)
    @property
    def plugin_version(self):
        """The file of the plugin release the context was last upgraded to (b1025)."""
        return self.shop / "plugin-version"

    def old_folders(self):
        """(folder of the system before the final layout, the folder of this layout it lands in), each a path in the
        context folder, as `migrate run` moves them (b1025)."""
        old, archive, sp = self.folder, self.records / "archive", self.folder / "docs/superpowers"
        return ((old / "decisions", self.decisions), (old / "work", self.work), (sp / "plans", archive / "plans"),
                (sp / "specs", archive / "design-notes"), (sp / "requests", archive / "requests"),
                (old / "adrs", self.records / "decision-arguments"), (old / "records", self.records))

    def adapter_specs(self):
        """The layout of each adapter spec the context holds (an index file in a folder of its adapters' folder), in
        the order of their folders' names."""
        held = sorted(self.adapters.glob("*")) if self.adapters.is_dir() else []
        return [spec for spec in (located(folder) for folder in held if folder.is_dir()) if spec.index.is_file()]

    def capability(self, name):
        """The capability file of the capability `name`."""
        return self.capabilities / ("%s.md" % name)

    def feature(self, name):
        """The feature file of the capability `name`."""
        return self.features / ("%s.feature" % name)

    def relative(self, path):
        """The path `path` as text relative to the context folder, with `/` (`spec/index.md`); a path outside it, such
        as a shop folder shared above it, with `..` (`../x/plugin-version`, b1045)."""
        try:
            return Path(path).relative_to(self.folder).as_posix()
        except ValueError:
            return Path(os.path.relpath(path, self.folder)).as_posix()

    def shown(self):
        """{entry: its path as text}, `code` a list, in the order of the layout file form."""
        return {"spec": str(self.spec), "features": str(self.features), "tests": str(self.tests),
                "code": [str(p) for p in self.code], "shop": str(self.shop)}


def holds_context(folder):
    return (Path(folder) / FILE).is_file() or (Path(folder) / DEFAULT["spec"] / "index.md").is_file()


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


def start_folder():
    """The folder a request starts in: the current directory."""
    return Path(os.getcwd())


def context_folder(start=None):
    """The context folder of a request that starts in `start` (default: the current directory), else `start` itself."""
    start = Path(start) if start is not None else start_folder()
    return found(start) or start


def root_option():
    """The default of an entry point's `--root`: the context folder from the current directory, as a path relative to
    it (`.` when the request starts in the context folder)."""
    here = os.getcwd()
    return os.path.relpath(context_folder(here), here)


def top_level(start):
    """The top level of the git repository the folder `start` is in, or None outside one (b1025)."""
    import subprocess
    done = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=start, capture_output=True, text=True)
    return Path(done.stdout.strip()) if done.returncode == 0 else None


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
    if set(data) - set(DEFAULT):
        raise refused(path, "it has no entry %s" % ", ".join(sorted(set(data) - set(DEFAULT))))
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
    for every entry the file leaves out or when the folder holds none; refused naming a layout file out of its form,
    and naming the shop file of a shop folder that lists context folders and holds no bounded context (shop r20)."""
    folder = Path(folder)
    shop_layout.refuse_bare(folder, holds_context)
    path = folder / FILE
    return _laid(folder, dict(DEFAULT, **(_entries(path) if path.is_file() else {})))


def default(folder=""):
    """The default layout in the context folder `folder`; with none, its paths relative to any context folder
    (`spec/index.md`), as a form names them."""
    return _laid(Path(folder), DEFAULT)


def _laid(folder, data):
    return Layout(folder, *(folder / data[key] for key in ("spec", "features", "tests")),
                  tuple(folder / p for p in data["code"]), folder / data["shop"])


def of(root=None):
    """The layout of the context folder of a request that starts in `root`."""
    return located(context_folder(root))
