"""items r247 (i1893): two ideas noted at once, each handler taking only a step of its scenario (`mine`), first in its
key's chain. `a concurrent change c1` that touches the item i1 is another `work idea`, which writes i1: a sitecustomize
on the run's PYTHONPATH starts it once the run has read the number of its new item and gives it `HEAD_START` seconds to
commit before the run goes on, so that a run which holds nothing from that reading to its commit takes the same number
and writes over it. The run ends once the other has ended too. The Thens read both items off HEAD, each by its title."""
import json
import os
import re
import sys
from pathlib import Path

from plumbing import layout

W, B, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_world_four"))
four = F.four
OWN, OTHER = "A new idea", "An idea noted at the same moment"
HEAD_START = 3
SITE = '''import atexit, importlib.abc, importlib.machinery, json, os, subprocess, sys
REPO, TITLE, MARK, HEAD_START = %r, %r, %r, %r


def beside():
    if os.path.exists(MARK):
        return
    open(MARK, "w").close()
    other = subprocess.Popen([sys.executable, sys.argv[0], "--root", REPO, "idea", TITLE], stdin=subprocess.DEVNULL,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)

    def ended():
        said, _ = other.communicate(timeout=60)
        with open(MARK, "w") as f:
            json.dump([other.returncode, said], f)
    atexit.register(ended)
    try:
        other.wait(HEAD_START)
    except subprocess.TimeoutExpired:
        pass


class Finder(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path, target=None):
        if name != "backlog_items":
            return None
        spec = importlib.machinery.PathFinder.find_spec(name, path)
        load = spec.loader.exec_module

        def exec_module(module):
            load(module)
            next_name = module.next_name

            def numbered(root):
                name = next_name(root)
                beside()
                return name
            module.next_name = numbered
        spec.loader.exec_module = exec_module
        return spec


sys.meta_path.insert(0, Finder())
'''


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "items" and "r247" in found.tags


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, "items")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def told(step):
    """What the scenario keeps: {"touched": the item the concurrent change touches, "ids": item id name -> its id}."""
    return step.context.setdefault("concurrent", {"touched": None, "ids": {}})


@first("GivenK", "concurrent change")
@first("GivenK", "item id")
@first("GivenK", "idea")
@first("GivenK", "item")
def given_thing(step):
    """A concurrent change, an item, an item id or an idea: made by the two runs of the When."""
    if not mine(step):
        return False


@first("GivenDoes", "touch")
def given_touches(step):
    """`the concurrent change c1 touches the item i1`: i1 is the item the other run writes."""
    if not mine(step):
        return False
    told(step)["touched"] = step.names[1]


@first("GivenDoes", "has")
def given_has(step):
    """`the item i1 has the item id i2`: the id the other run gives it, read at the Thens."""
    if not mine(step):
        return False
    assert step.names[0] == told(step)["touched"], step.text


@first("WhenRuns", "`work idea`")
def notes(step):
    if not mine(step):
        return False
    site = step.request.getfixturevalue("tmp_path_factory").mktemp("concurrent")
    step.context["beside"] = site / "made"
    (site / "sitecustomize.py").write_text(SITE % (str(step.repo), OTHER, str(site / "made"), HEAD_START))
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(filter(None, [str(site), os.environ.get("PYTHONPATH")])))
    B.run_work(step, "idea", OWN, env=env)


def _kept(step, title):
    """The id of the one item of HEAD whose title is `title`, its file name and the end of its `id:`."""
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    lay = layout.located(step.repo)
    files = W.git(step.repo, "ls-tree", "--name-only", "HEAD", lay.relative(lay.backlog) + "/").split()
    texts = {Path(rel).stem: W.git(step.repo, "show", "HEAD:%s" % rel) for rel in files}
    found = [name for name, text in texts.items() if "\n# %s\n" % title in text]
    assert len(found) == 1, (step.text, title, texts, done.stdout)
    assert re.search(r"(?m)^id: .*/%s$" % found[0], texts[found[0]]), texts[found[0]]
    return found[0]


def keeps(step):
    """`the backlog service keeps the concurrent change c1`: the other run was made and done, and HEAD holds its item;
    `keeps the item i4`: HEAD holds the item of the run's own idea."""
    if not mine(step):
        return False
    if step.nps[0].startswith("the concurrent change "):
        assert step.context["beside"].exists(), "%s: no other request ran beside the run" % step.text
        code, said = json.loads(step.context["beside"].read_text())
        assert code == 0 and "outcome: done" in said, (step.text, code, said)
        _kept(step, OTHER)
    else:
        _kept(step, OWN)


for verb in sys.modules["vocab"].vocab4.requested.KEEPS:
    first("ThenDoes", verb)(keeps)


@first("ThenDoes", "has")
def has_id(step):
    """`the item i4 has the item id i5`: an id of its own, another than the item the concurrent change touches has."""
    if not mine(step):
        return False
    own, other = _kept(step, OWN), _kept(step, OTHER)
    assert own != other, (step.text, own, other)
