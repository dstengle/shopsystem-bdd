"""Where the suite finds the plugin it tests (decision 0170, b1062), found here alone: the context folder, the folder
above tests/ (`CONTEXT`); the plugin, the context folder when it holds the plugin's manifest and grammar (the layout
before 0170), else the context folder's plugin/ folder (`PLUGIN`); and the plugin's scripts (`SCRIPTS`), put on the
import path by `on_path`; and the context's own code map (`CODE_MAP`). Every other part of the plugin a test reads
is plumbing/plugin_home's, and every folder of the context its layout's (plumbing/layout)."""
import sys
from pathlib import Path

CONTEXT = Path(__file__).resolve().parents[1]
MANIFEST = Path(".claude-plugin", "plugin.json")


def plugin(context):
    """The plugin's folder of the context folder `context`: `context` itself when it holds the plugin's manifest and
    its grammar, else its plugin/ folder."""
    if (context / MANIFEST).is_file() and (context / "grammar").is_dir():
        return context
    return context / "plugin"


PLUGIN = plugin(CONTEXT)
SCRIPTS = PLUGIN / "scripts"
# the context's own, not a part of the plugin; where it lands in 0170's layout is b1020's
CODE_MAP = CONTEXT / "docs" / "reference" / "code-map.md"


def on_path(first=False):
    """Put the plugin's scripts on the import path: last when they are not on it, or first (`first`), moved there
    when they are."""
    where = str(SCRIPTS)
    if first and where in sys.path:
        sys.path.remove(where)
    if first:
        sys.path.insert(0, where)
    elif where not in sys.path:
        sys.path.append(where)
