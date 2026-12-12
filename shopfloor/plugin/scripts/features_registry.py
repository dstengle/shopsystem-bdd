"""The step vocabulary an audit (`shop features vocab --check`) reads: the file `vocab.py` with which handlers claim the
steps they run, that of the context at `root`, its tests' scenarios folder, else that of the context the plugin's home is
part of (tests are a context's, never the plugin's: decision 0170, b1062), which an installed plugin does not have.
With neither, an audit is refused naming the context (`registry`, scenarios r54, i1502)."""
import importlib.util
import sys

from plumbing import layout, plugin_home, shop_files
from plumbing.shop_refused import Refused

REASON = "bounded context with no step vocabulary"


def vocabulary(root):
    """The path of the step vocabulary an audit of the context at `root` reads, or None when there is none."""
    for folder in (root, layout.context_folder(plugin_home.HOME)):
        path = layout.located(folder).scenarios / "vocab.py"
        if path.is_file():
            return path
    return None


def registry(root):
    """The handler registry, loaded once as `vocab`; refused when no step vocabulary exists."""
    if "vocab" not in sys.modules:
        path = vocabulary(root)
        if path is None:
            raise Refused("nothing audited: neither {names} nor the plugin holds a step vocabulary (vocab.py among its "
                          "scenario tests): %s; run the suite instead, `shop features test`" % REASON, reason=REASON,
                          names=["bounded context:bounded-context/%s" % shop_files.context_path(root)])
        spec = importlib.util.spec_from_file_location("vocab", str(path))
        sys.modules["vocab"] = module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return sys.modules["vocab"]
