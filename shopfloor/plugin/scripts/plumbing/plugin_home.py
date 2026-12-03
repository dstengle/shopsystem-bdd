"""Where the plugin keeps its own parts (decisions 0165 and 0170, b1021, b1062, b1020), found here alone: its home, the
folder above the scripts this module is in when it holds the plugin's grammar, else the folder `$CLAUDE_PLUGIN_ROOT`
names (`HOME`); its scripts, grammar, packs, docs, skills, agents, hooks, manifest, README and CHANGELOG, and a script
by its name (`script`). The context folder the plugin is developed in (`PLACE`: shopfloor's, whose plugin is its
plugin/ folder; the home itself for a plugin installed alone) keeps the grammar's corpus beside the plugin (`CORPUS`),
never installed; a path as text from there (`in_context`), and as a context's tree keeps it (`in_tree`). A context's own
folders, its tests among them, are plumbing/layout's. Standard library only."""
import os
from pathlib import Path


def _home():
    here = Path(__file__).resolve().parents[2]
    named = os.environ.get("CLAUDE_PLUGIN_ROOT")
    if (here / "grammar").is_dir() or not named:
        return here
    return Path(named).resolve()


def _place(home):
    """The nearest folder above the home, no higher than the top level of its git repository, that holds a layout
    file or an index file (plumbing/layout's rule), else the home."""
    for folder in home.parents:
        if (folder / "context.toml").is_file() or (folder / "spec" / "index.md").is_file():
            return folder
        if (folder / ".git").exists():
            break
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
MANIFEST = HOME / ".claude-plugin" / "plugin.json"
README = HOME / "README.md"
CHANGELOG = HOME / "CHANGELOG.md"


def relative(path):
    """The plugin's path `path` as text relative to its home, with `/` (`grammar/rules.md`)."""
    return Path(path).relative_to(HOME).as_posix()


def in_context(path):
    """The path `path` of the plugin, or of its corpus, as text relative to the context folder it is developed in,
    with `/`: where a context's tree keeps it (`plugin/grammar/rules.md` and `grammar/corpus/spec` in shopfloor's,
    `grammar/rules.md` beside an installed plugin)."""
    return Path(path).relative_to(PLACE).as_posix()


def in_tree(tree, path):
    """The path `path` of the plugin, or of its corpus, as the context folder `tree` keeps it: a part of the plugin in
    the tree's folder of the plugin when it holds one (shopfloor's `plugin/`), else at its place from the plugin's home
    (a context that keeps the catalogues at its top, `grammar/rules.md`); the corpus at its place (`in_context`)."""
    path, tree = Path(path), Path(tree)
    if not path.is_relative_to(HOME):
        return tree / in_context(path)
    folder = tree / in_context(HOME)
    return (folder if folder.is_dir() else tree) / relative(path)


def script(name):
    """The plugin's script or Python file `name` (`spec`, `model.lp`, `adapter_cli_probe.py`)."""
    return SCRIPTS / name
