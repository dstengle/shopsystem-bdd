"""Where the shop's plugin the tests run with is: `scripts()` gives its scripts folder, whichever test files are run.

It is the folder `work_items` is importable from (PYTHONPATH, or the shop's own run), else the one in
`$CLAUDE_PLUGIN_ROOT`, else the one in the plugin cache's folder of the release `.shop/plugin-version` names."""
import importlib.util
import os
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def scripts():
    found = importlib.util.find_spec("work_items")
    if found is not None:
        return pathlib.Path(found.origin).resolve().parent
    root = os.environ.get("CLAUDE_PLUGIN_ROOT")
    places = [pathlib.Path(root) / "scripts"] if root else []
    release = ROOT / ".shop" / "plugin-version"
    if release.is_file():
        home = pathlib.Path(os.environ.get("CLAUDE_CONFIG_DIR") or pathlib.Path.home() / ".claude")
        version = release.read_text().strip()
        places += sorted((home / "plugins" / "cache").glob("*/shopfloor/%s/scripts" % version))
        places += sorted((home / "plugins" / "cache").glob("*/shopsystem-bdd/%s/scripts" % version))
    for place in places:
        if (place / "work_items.py").is_file():
            return place
    raise pytest.UsageError("the plugin's pytest plugin work_items is not found: put the plugin's scripts on "
                            "PYTHONPATH or name the plugin in $CLAUDE_PLUGIN_ROOT")
