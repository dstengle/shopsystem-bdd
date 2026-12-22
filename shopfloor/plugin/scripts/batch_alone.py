"""The tests of a context check that broke run again alone (reviews r51-r54, i1847): `environment` gives the check's own
command an environment in which pytest runs only the tests `ids` names, whatever paths the command names. A test id
after a path that holds it would run the whole path again, so this module is loaded as a pytest plugin instead
(`PYTEST_ADDOPTS`, the plugin's scripts being on PYTHONPATH) and deselects every other test.

As a plugin it runs in the other context's own interpreter: standard library alone. The process that collects takes both
variables back out of the environment, so that a pytest a test starts runs all of its tests; an xdist controller, which
collects nothing, leaves them for its workers. An id is matched as pytest's short summary names it, from the folder
pytest was started in, an error of a whole file (`ERROR <file>`) by the file."""
import json
import os
import re

IDS = "SHOPSYSTEM_ALONE"
ADDOPTS = "PYTEST_ADDOPTS"
LOADED = "-p batch_alone"
GROUP = re.compile(r"@[^\[\]@/:]+$")      # xdist's `@<group>`, as batch_rerun reads it


def environment(env, ids):
    """`env` with only the tests `ids` to run."""
    return {**env, IDS: json.dumps(list(ids)), ADDOPTS: ("%s %s" % (env.get(ADDOPTS, ""), LOADED)).strip()}


def _taken():
    """The ids, both variables put back as they were."""
    ids = json.loads(os.environ.pop(IDS))
    before = os.environ.pop(ADDOPTS, "").removesuffix(LOADED).strip()
    if before:
        os.environ[ADDOPTS] = before
    return ids


def pytest_collection_modifyitems(config, items):
    if IDS not in os.environ:
        return
    ids, kept, gone = _taken(), [], []
    for item in items:
        name = GROUP.sub("", config.cwd_relative_nodeid(item.nodeid))
        (kept if any(name == i or name.startswith(i + "::") for i in ids) else gone).append(item)
    if gone:
        config.hook.pytest_deselected(items=gone)
        items[:] = kept
