"""The docs' front door and the upgrading page in reading order (b1139): every reading path of docs/index.md's
"Where to start" begins at Getting started, its map has a Tutorial node, and docs/upgrading.md gives its
"From <a> to <b>" sections newest first, as the changelog does."""
import re

from plumbing import plugin_home

DOCS = plugin_home.DOCS
PATH = re.compile(r"^\*\*If [^*]+\*\*.*?(?=^\*\*If |^## |\Z)", re.DOTALL | re.MULTILINE)
LINK = re.compile(r"\]\(([^)]+)\)")
FROM = re.compile(r"^## From (\d+(?:\.\d+)+) to (\d+(?:\.\d+)+)\s*$", re.MULTILINE)


def _section(text, heading):
    start = text.index(heading)
    end = text.find("\n## ", start + len(heading))
    return text[start:end if end >= 0 else len(text)]


def _version(text):
    return tuple(int(n) for n in text.split("."))


def test_every_reading_path_starts_at_getting_started():
    paths = PATH.findall(_section((DOCS / "index.md").read_text(encoding="utf-8"), "## Where to start"))
    assert len(paths) >= 4, paths
    for path in paths:
        links = LINK.findall(path)
        assert links and links[0] == "getting-started.md", path.splitlines()[0]


def test_the_map_has_a_tutorial_node_after_getting_started():
    chart = _section((DOCS / "index.md").read_text(encoding="utf-8"), "## The map")
    assert re.search(r"\bGS\b[^\n]*-->\s*TU\[Tutorial\]", chart), chart


def test_upgrading_lists_its_newest_release_first():
    targets = [_version(b) for _, b in FROM.findall((DOCS / "upgrading.md").read_text(encoding="utf-8"))]
    assert len(targets) >= 2
    assert targets == sorted(targets, reverse=True), targets
