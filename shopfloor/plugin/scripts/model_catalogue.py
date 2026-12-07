"""The catalogues as specification artifacts (b370): a part of Model (model_facts) that reads the rule catalogue
(`grammar/rules.md`) and the construct catalogue (`grammar/constructs.md`) a context keeps, one `## <code>` heading an
entry, each entry named `<catalogue>#<code>`.

Facts: `node(E, "catalogue-entry")`, `purpose(E)` of an entry with a `- Purpose:` line, `entry_item(E, I)` of each
item its `- Since:` and `- Changed:` lines name (`b<n>`, an item of the context the catalogue's header names, else of
this one), `entry_release(E, V)` of each release they name that is a `## <version>` section of CHANGELOG.md (an
entry from before items were tracked), `item_status(I, S)` of each item of `.shop/backlog/`, `rule_catalogue(P)` and `catalogued_rule(C)` of the
rule catalogue's codes, and `cites_rule(Q, C)` of each rule code a live requirement names in backticks or quotes:
model.lp's v_c1 (a requirement names a rule the rule catalogue has no entry of), v_c2 (an entry with no purpose), v_c3
(an entry that mentions no item and no release) and v_c4 (an entry that mentions an item that is not delivered). A context that keeps
no catalogue has no fact of it. The plugin's own context reads its catalogues and CHANGELOG.md in the plugin's home,
which may be a folder of it (decision 0170, b1062); any other context in its context folder."""
import re
from pathlib import Path

from model_parse import frontmatter
from plumbing import layout, plugin_home

CATALOGUES = tuple(plugin_home.relative(p) for p in (plugin_home.RULES, plugin_home.CONSTRUCTS))
RULES = CATALOGUES[0]
CODE = re.compile(r"v\d+[a-z]?|v_[a-z]\w*|w_[a-z]\w*")      # a rule's code, as model.lp's labels give them
CITED = re.compile(r"`([^`]+)`|\"([^\"]+)\"")
HEADING = re.compile(r"^## (\S+)[ \t]*$", re.MULTILINE)
OWNER = re.compile(r"name items of `([^`]+)`")
VERSION = re.compile(r"\b(\d+\.\d+\.\d+)\b")
RELEASE = re.compile(r"^## (\d+\.\d+\.\d+)\b", re.MULTILINE)
ITEMS = re.compile(r"^- (?:Since|Changed): (.*)$", re.MULTILINE)


def entries(text):
    """[(code, the entry's text)] of a catalogue, in its order."""
    found = list(HEADING.finditer(text))
    return [(m.group(1), text[m.end():found[i + 1].start() if i + 1 < len(found) else len(text)])
            for i, m in enumerate(found)]


def items(body):
    """The items an entry's Since: and Changed: lines name (`i<n>`, or `b<n>` of the earlier id form), in order."""
    return [n for line in ITEMS.findall(body) for n in re.findall(r"\b[ib][1-9]\d*\b", line)]


def versions(body):
    """The versions an entry's Since: and Changed: lines name, in order."""
    return [v for line in ITEMS.findall(body) for v in VERSION.findall(line)]


def home(root):
    """The folder the catalogues and CHANGELOG.md of the context at `root` are read in: the plugin's home when the
    context is the plugin's own (its context folder is or holds the plugin's home), else the plugin's place in the
    context folder (the context folder, or plugin/ in a tree of shopfloor's, plugin_home.in_tree)."""
    folder = Path(root).resolve()
    if folder == plugin_home.HOME or folder in plugin_home.HOME.parents:
        return plugin_home.HOME
    return plugin_home.in_tree(root, plugin_home.HOME)


def releases(root):
    """The versions CHANGELOG.md has a `## <version>` section of."""
    path = home(root) / plugin_home.relative(plugin_home.CHANGELOG)
    return set(RELEASE.findall(path.read_text())) if path.is_file() else set()


def cited(text):
    """The rule codes a line names in backticks or quotes, each once."""
    return list(dict.fromkeys(c for pair in CITED.findall(text) for c in pair if c and CODE.fullmatch(c)))


class CatalogueReading:
    """The part of Model that reads the catalogues and the items their entries mention."""

    def read_catalogues(self):
        kept = [rel for rel in CATALOGUES if (home(self.root) / rel).is_file()]
        if not kept:
            return
        for path in sorted(layout.located(self.root).backlog.glob("*.md")):
            if not re.fullmatch(r"[ib][1-9]\d*", path.stem):
                continue
            data, _ = frontmatter(path.read_text())
            if data.get("id") and data.get("status"):
                self.fact("item_status", str(data["id"]), str(data["status"]))
        shipped = releases(self.root)
        for rel in kept:
            text = (home(self.root) / rel).read_text()
            owner = OWNER.search(text.split("\n## ", 1)[0])
            owner = owner.group(1) if owner else self.path
            if rel == RULES:
                self.fact("rule_catalogue", rel)
            for code, body in entries(text):
                ident = "%s#%s" % (rel, code)
                self.node(ident, "catalogue-entry")
                if rel == RULES:
                    self.fact("catalogued_rule", code)
                if re.search(r"^- Purpose: \S", body, re.MULTILINE):
                    self.fact("purpose", ident)
                for n in dict.fromkeys(items(body)):
                    self.fact("entry_item", ident, "item/%s/%s" % (owner, n))
                for version in dict.fromkeys(versions(body)):
                    if version in shipped:
                        self.fact("entry_release", ident, version)
        if RULES in kept:
            for qid, text in sorted(self.req_text.items()):
                for code in cited(text):
                    self.fact("cites_rule", qid, code)
