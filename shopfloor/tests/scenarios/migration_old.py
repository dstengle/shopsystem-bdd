"""The repository `migrate` runs in, for migration-tools' handlers (`Old`, also the `old` fixture conftest gives):
files written, committed, and remembered as they were; and the plugin `migrate` runs from (`plugin`)."""
import atexit
import json
import pathlib
import shutil
import subprocess
import tempfile

from plumbing import plugin_home

CONTEXT = "example.org/acme/shop"
PLUGIN = plugin_home.HOME
TARGET = "0.31.0"     # the release migration-tools' scenarios describe
_copy = {}


def number(version):
    return tuple(int(p) for p in version.split("."))


def plugin(version=None, last=None, now=None, own=False):
    """(root, version) of the plugin the scenarios run: a copy of this one's scripts and hooks whose plugin.json says
    `version` (the release of `migrate` a Given gave), made once a version; with none, this one, or, while its
    version is below TARGET, such a copy of TARGET. With `last`, a release, the copy holds no upgrade step after it:
    the world of a scenario whose every upgrade step is not after a release (upgrades#r67). With `now`, an upgrade
    step's name, the copy has that step alone, as one of its own release `version`, whichever release brought it: the
    world of a scenario whose files are in the forms of the releases since (upgrades#r71 to r77); with `own` too, the
    step alone at the release it is keyed in STEPS (upgrades#r80)."""
    data = json.loads(plugin_home.MANIFEST.read_text())
    if version is None:
        if number(data["version"]) >= number(TARGET) and last is None:
            return PLUGIN, data["version"]
        version = data["version"] if last is not None and number(data["version"]) >= number(TARGET) else TARGET
    if (version, last, now, own) not in _copy:
        root = pathlib.Path(tempfile.mkdtemp())
        atexit.register(shutil.rmtree, root, True)
        for part in ("scripts", "hooks", "grammar"):     # the grammar a step that parses or checks reads (b851)
            shutil.copytree(PLUGIN / part, root / part, ignore=shutil.ignore_patterns("__pycache__"))
        (root / ".claude-plugin").mkdir()
        (root / ".claude-plugin/plugin.json").write_text(json.dumps(dict(data, version=version), indent=2) + "\n")
        if last is not None:
            steps(root, "[s for s in STEPS if number(s[0]) <= number(%r)]" % last)
        if now is not None:
            steps(root, ("[s for s in STEPS if s[1] == %r]" % now) if own else
                  "[(%r, *s[1:]) for s in STEPS if s[1] == %r]" % (version, now))
        _copy[(version, last, now, own)] = root
    return _copy[(version, last, now, own)], version


def steps(root, value):
    """Give the copy's upgrade steps the value of the expression `value`."""
    from upgrades import migrate_upgrade
    scripts = root / plugin_home.SCRIPTS.relative_to(PLUGIN)
    module = scripts / pathlib.Path(*migrate_upgrade.__name__.split(".")).with_suffix(".py")
    module.write_text(module.read_text() + "\nSTEPS = %s\n" % value)


class Old:
    """A repository on the old system: files written, committed, and remembered as they were."""

    def __init__(self, root):
        self.root = root
        self.before = {}
        self.git("init", "-q")

    def git(self, *args):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=self.root,
                              capture_output=True, text=True)

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "old system")
        self.keep()

    def keep(self):
        """Remember each file as it is, and what git status says (nothing, after a commit)."""
        self.before = {p.relative_to(self.root).as_posix(): p.read_bytes()
                       for p in self.root.rglob("*") if p.is_file() and ".git" not in p.relative_to(self.root).parts}
        self.status = self.git("status", "--porcelain").stdout

    def untracked(self, rel, text):
        """A file written after the commit and never added."""
        self.write(rel, text)
        self.keep()

    def read(self, rel):
        return (self.root / rel).read_text()


