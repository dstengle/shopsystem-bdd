"""The generated features' scenarios: one `test_<capability>.py` a capability binds its feature's steps.

The plugin's pytest plugin `work_items` is loaded here, from the scripts folder shop_plugin finds, so that a plain
`python -m pytest` registers each @g<n> and @r<n> tag as a mark and runs a scenario of an `unbuilt:` requirement as a
strict expected failure."""
import importlib.util
import sys

import shop_plugin


def pytest_configure(config):
    if config.pluginmanager.has_plugin("work_items"):     # loaded already, as by -p work_items
        return
    if importlib.util.find_spec("work_items") is None:
        sys.path.append(str(shop_plugin.scripts()))
    config.pluginmanager.import_plugin("work_items")
