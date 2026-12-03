"""Where the plugin keeps its own parts (decisions 0165 and 0170, b1021, b1062), found here alone: its home, the folder
above the scripts this module is in when it holds the plugin's grammar, else the folder `$CLAUDE_PLUGIN_ROOT` names
(`HOME`); its scripts, grammar, packs, docs, skills, agents, hooks, manifest, README and CHANGELOG, and a script by
its name (`script`). A context's own folders, its tests among them, are plumbing/layout's. Standard library only."""
import os
from pathlib import Path


def _home():
    here = Path(__file__).resolve().parents[2]
    named = os.environ.get("CLAUDE_PLUGIN_ROOT")
    if (here / "grammar").is_dir() or not named:
        return here
    return Path(named).resolve()


HOME = _home()
SCRIPTS = Path(__file__).resolve().parents[1]
GRAMMAR = HOME / "grammar"
PACKS = GRAMMAR / "packs"
RULES = GRAMMAR / "rules.md"
CONSTRUCTS = GRAMMAR / "constructs.md"
CATALOGUE_ENTRIES = GRAMMAR / "catalogue-entries.toml"
CORPUS = GRAMMAR / "corpus"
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


def script(name):
    """The plugin's script or Python file `name` (`spec`, `model.lp`, `adapter_cli_probe.py`)."""
    return SCRIPTS / name
