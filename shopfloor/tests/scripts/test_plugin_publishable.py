"""The plugin's folder publishable as a repository of its own (b1017, decision 0171): its manifest names it shopfloor,
its marketplace file offers it from ./, no subagent type or skill is named shopsystem-bdd:<name> any more (but in
the upgrading page's section that tells the move), the docs install it as shopfloor@shopfloor, and every relative
link of a Markdown file of the folder resolves to a file inside it."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from docs_testing import links
from plumbing import plugin_home

HOME = plugin_home.HOME
OLD = "shopsystem-bdd:"
MOVE = "## From 0.50"          # the upgrading section that tells the move from the old name
ADD = "/plugin marketplace add dstengle/shopfloor"
INSTALL = "/plugin install shopfloor@shopfloor"


def _json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def _text_files():
    for p in sorted(HOME.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts and p.suffix not in (".pgf", ".gfo", ".pyc"):
            try:
                yield p, p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue


def _without_move(text):
    """The upgrading page without its section that tells the move (to the next `## ` heading)."""
    start = text.find(MOVE)
    if start < 0:
        return text
    end = text.find("\n## ", start + len(MOVE))
    return text[:start] + (text[end:] if end >= 0 else "")


def test_the_manifest_names_the_plugin_shopfloor():
    assert _json(HOME / ".claude-plugin" / "plugin.json")["name"] == "shopfloor"


def test_the_marketplace_file_offers_shopfloor_from_its_own_folder():
    market = _json(HOME / ".claude-plugin" / "marketplace.json")
    assert market["name"] == "shopfloor"
    assert market["owner"]["name"]
    offered = [(p["name"], p["source"]) for p in market["plugins"]]
    assert offered == [("shopfloor", "./")]


def test_no_name_of_the_old_plugin_is_left():
    left = []
    for path, text in _text_files():
        if path == plugin_home.DOCS / "upgrading.md":
            text = _without_move(text)
        left += ["%s:%d" % (path.relative_to(HOME), n) for n, line in enumerate(text.splitlines(), 1) if OLD in line]
    assert not left, "names shopsystem-bdd:<name>: %s" % ", ".join(left)


def test_the_upgrading_page_tells_the_move_to_shopfloor():
    text = (plugin_home.DOCS / "upgrading.md").read_text(encoding="utf-8")
    start = text.find(MOVE)
    assert start >= 0, "docs/upgrading.md has no section %s" % MOVE
    section = text[start:text.find("\n## ", start + 1)]
    for words in ("shopsystem-bdd", ADD, INSTALL):
        assert words in section, "the section %s does not say %s" % (MOVE, words)


def test_the_docs_install_shopfloor_at_shopfloor():
    for page in ("getting-started.md", "upgrading.md", "reference/commands.md"):
        text = (plugin_home.DOCS / page).read_text(encoding="utf-8")
        assert "shopfloor@shopfloor" in text, "docs/%s does not name shopfloor@shopfloor" % page
        assert "shopsystem-bdd@shopsystem-bdd" not in _without_move(text), "docs/%s names the old install" % page
    start = (plugin_home.DOCS / "getting-started.md").read_text(encoding="utf-8")
    assert ADD in start and INSTALL in start


def test_every_relative_link_resolves_inside_the_folder():
    out = []
    for page in sorted(HOME.rglob("*.md")):
        for n, target in links(page.read_text(encoding="utf-8")):
            path = target.partition("#")[0]
            if not path:
                continue
            file = (page.parent / path).resolve()
            if not file.exists() or HOME.resolve() not in file.parents:
                out.append("%s:%d links %s" % (page.relative_to(HOME), n, target))
    assert not out, "relative links that leave the plugin's folder or name no file: %s" % ", ".join(out)

