"""Where the plugin keeps its own parts (decisions 0165 and 0170, b1021, b1062, b1020), found here alone: its home, the
folder above the scripts this module is in when it holds the plugin's grammar, else the folder `$CLAUDE_PLUGIN_ROOT`
names (`HOME`); its scripts, grammar, packs, docs, skills, agents, hooks, shipped graphs, built front end, manifest,
README, CHANGELOG and its tasks' changelog entries' folder, a script by its name (`script`) and a shipped graph by its
operation (`graph`). The context folder the plugin is developed in
(`PLACE`: shopfloor's, whose plugin is its plugin/ folder; the home itself for a plugin installed alone) keeps the
grammar's corpus beside the plugin (`CORPUS`), never installed; a path as text from there (`in_context`), and as a
context's tree keeps it (`in_tree`). A context's own folders, its tests among them, are plumbing/layout's; the folder
a context's layout keeps a plugin in is read from that layout (`plugin_folder`). Standard library only, and
plumbing/layout there."""
import os
from pathlib import Path


def _home():
    here = Path(__file__).resolve().parents[2]
    named = os.environ.get("CLAUDE_PLUGIN_ROOT")
    if (here / "grammar").is_dir() or not named:
        return here
    return Path(named).resolve()


def _place(home):
    """The nearest folder above the home that holds a layout file or an index file (plumbing/layout's rule) and is
    no higher than the top level of the git repository the home is in, else the home: one outside a repository (a
    plugin installed alone) is its own place, and a folder above the top level is never taken."""
    found = None
    for folder in (home, *home.parents):
        if (folder / ".git").exists():
            return found or home
        if found is None and folder != home and (
                (folder / "context.toml").is_file() or (folder / "spec" / "index.md").is_file()):
            found = folder
    return home


HOME = _home()
PLACE = _place(HOME)
SCRIPTS = Path(__file__).resolve().parents[1]
GRAMMAR = HOME / "grammar"
PACKS = GRAMMAR / "packs"
RULES = GRAMMAR / "rules.md"
CONSTRUCTS = GRAMMAR / "constructs.md"
CATALOGUE_ENTRIES = GRAMMAR / "catalogue-entries.toml"
CORPUS = PLACE / "grammar" / "corpus"
SPEC_CORPUS = CORPUS / "spec"
DOCS = HOME / "docs"
SKILLS = HOME / "skills"
AGENTS = HOME / "agents"
HOOKS = HOME / "hooks"
GRAPHS = HOME / "graphs"
WEB = HOME / "web"      # the front end, already built (decision 0231)
MANIFEST = HOME / ".claude-plugin" / "plugin.json"
README = HOME / "README.md"
CHANGELOG = HOME / "CHANGELOG.md"
CHANGELOG_ENTRIES = HOME / "changelog.d"     # a task's changelog entry, `batch-<n>-t<k>.md` (b1185)


def relative(path):
    """The plugin's path `path` as text relative to its home, with `/` (`grammar/rules.md`)."""
    return Path(path).relative_to(HOME).as_posix()


def in_context(path):
    """The path `path` of the plugin, or of its corpus, as text relative to the context folder it is developed in,
    with `/`: where a context's tree keeps it (`plugin/grammar/rules.md` and `grammar/corpus/spec` in shopfloor's,
    `grammar/rules.md` beside an installed plugin)."""
    return Path(path).relative_to(PLACE).as_posix()


def plugin_folder(tree):
    """The folder of the context folder `tree` that holds a plugin, read from the context's own layout: the folder
    above one of its code folders that holds the plugin's grammar and manifest (shopfloor's `plugin/`, its layout's
    code `plugin/scripts`, decision 0170), else None."""
    # imported here alone: plumbing/layout imports nothing of this module
    from plumbing import layout
    for code in layout.located(tree).code:
        if (code.parent / relative(GRAMMAR)).is_dir() and (code.parent / relative(MANIFEST)).is_file():
            return code.parent
    return None


def in_tree(tree, path):
    """The path `path` of the plugin, or of its corpus, as the context folder `tree` keeps it: a part of the plugin in
    the tree's folder of the plugin when its layout names one (`plugin_folder`), else at its place from the plugin's
    home (a context that keeps the catalogues at its top, `grammar/rules.md`); the corpus at its place in the context
    folder (`grammar/corpus/...`, `in_context`)."""
    path, tree = Path(path), Path(tree)
    if path == CORPUS or path.is_relative_to(CORPUS):
        return tree / in_context(path)
    return (plugin_folder(tree) or tree) / relative(path)


def script(name):
    """The plugin's script or Python file `name` (`spec`, `model.lp`, `adapter_cli_probe.py`)."""
    return SCRIPTS / name


def graph(operation):
    """The graph the plugin ships for the operation `<service>.<operation>` (i1546)."""
    return GRAPHS / ("%s.json" % operation)
