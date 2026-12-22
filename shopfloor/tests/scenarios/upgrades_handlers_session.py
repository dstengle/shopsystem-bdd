"""upgrades' session start that tells the person of each context of the shop behind the plugin (r104-r106, i1885), each
handler a `local` of work_queue_world's table taken before migration-tools' own, of those scenarios alone, told by their
requirement tag (`mine`). At the When a shop is written: its shop file lists the context folder c1 by each name a Given
gives it, and by each name a Given says it does not have, another context folder, on the plugin's release. The
SessionStart hook of hooks.json then runs in the shop's top level, in c1 and in the other context folder, each with a
cache of its own (`XDG_CACHE_HOME`) that holds the plugin notice p1. The Thens read what each run told the person, the
`systemMessage` of the hook's JSON, and the plugin notices its cache holds."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from plumbing import layout, shop_layout

from scenarios import migration_tools_handlers as M
from scenarios.migration_old import CONTEXT, Old
from scenarios.requested import KEEPS

local = M.local
IDS = {"r104", "r105", "r106"}
INDEX = "---\nid: bounded-context/%s/%%s\nkind: bounded-context\n---\n" % CONTEXT
HERE, OTHER = "c1", "beside"     # the context folder of the Givens, and the one of the names it does not have


def scenario(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "upgrades":
        return None
    return found


def mine(step):
    found = scenario(step)
    return found is not None and bool(IDS & set(found.tags))


def givens(step, pattern):
    return [m.group(1) for s in scenario(step).steps if s.type == "given" and (m := re.search(pattern, s.name))]


def written(step):
    """The shop, committed: what its Givens say of c1, and the other context folder on the plugin's release."""
    names = {name: HERE for name in givens(step, r"^the context folder c1 has the context name (\w+)$")} or {HERE: HERE}
    names.update(dict.fromkeys(givens(step, r"does not have the context name (\w+)$"), OTHER))
    names.setdefault("other", OTHER)
    old = step.context["old"] = Old(step.repo)
    old.write(shop_layout.file("").as_posix(), shop_layout.render(names))
    for folder, release in ((HERE, step.context["repository release"]), (OTHER, step.context["migrate"])):
        lay = layout.default(folder)
        old.write(lay.index, INDEX % folder)
        old.write(lay.plugin_version, release + "\n")
    old.commit()
    step.context["commits"] = len(old.git("log", "--oneline").stdout.splitlines())


def notices(cache):
    """{context folder: the releases the person was told of} the cache's plugin notices hold."""
    out = {}
    for path in sorted(cache.glob("shopsystem-bdd/notices/*/*")):
        out.setdefault(path.read_text().strip(), set()).add(path.name)
    return out


def starts(step, folder, cache):
    """What the first SessionStart hook tells the person in `folder`, "" when it tells them nothing."""
    root = M.ours(step)[0]
    command = json.loads((root / "hooks/hooks.json").read_text())["hooks"]["SessionStart"][0]["hooks"][0]["command"]
    done = subprocess.run(command, shell=True, cwd=folder, capture_output=True, text=True,
                          env=dict(os.environ, CLAUDE_PLUGIN_ROOT=str(root), XDG_CACHE_HOME=str(cache), **M.WHO))
    assert (done.returncode, done.stderr) == (0, ""), done
    step.context["done"] = done
    return json.loads(done.stdout)["systemMessage"] if done.stdout.startswith("{") else ""


@local("WhenRuns")
def runs(step):
    if not mine(step):
        return False
    from upgrades import migrate_upgrade_session     # imported here: the audit loads this file over a base without it
    written(step)
    before = givens(step, r"^the release of the plugin notice p1 is `([\d.]+)`$")
    step.context["told"] = []
    for place in ("", HERE, OTHER):
        cache = step.request.getfixturevalue("tmp_path_factory").mktemp("cache")
        for release in before:
            with step.request.getfixturevalue("monkeypatch").context() as patched:
                patched.setenv("XDG_CACHE_HOME", str(cache))
                migrate_upgrade_session.keep((step.repo / HERE).resolve(), release)
        folder = step.repo / place
        step.context["told"].append((starts(step, folder, cache), starts(step, folder, cache), cache, set(before)))
    return None


def words(step, np):
    """The words the person is told for the thing a noun phrase names."""
    if np.startswith("`"):
        return M.bare(np)
    if " context name " in np:
        return np.split()[-1]
    if "release of the repository" in np:
        return step.context["repository release"]
    assert re.search(r"release of (this|the) plugin", np), "upgrades_handlers_session takes no Then of %s" % np
    return step.context["migrate"]


def says(message, word):
    return re.search(r"(?<![\w.])%s(?![\w]|\.\d)" % re.escape(word), message) is not None


@local("ThenPrints")
def told(step):
    """The person is told it wherever the session starts; a needed upgrade each time, a release with nothing to be
    done once."""
    if not mine(step):
        return False
    for first, second, _, _ in step.context["told"]:
        for np in step.nps:
            assert says(first, words(step, np)), (np, first)
        assert second == (first if "an upgrade is needed" in first else ""), (first, second)
    return None


@local("ThenPrintsNot")
def not_told(step):
    if not mine(step):
        return False
    for first, second, _, _ in step.context["told"]:
        for np in step.nps:
            assert first and not says(first + "\n" + second, words(step, np)), (np, first)
    return None


def noticed(step):
    """c1's plugin notices are p1 and one of the plugin's release, and no other context folder has one."""
    for _, _, cache, before in step.context["told"]:
        assert notices(cache) == {str((step.repo / HERE).resolve()): before | {step.context["migrate"]}}, notices(cache)


@local("ThenDoes")
def kept(step):
    """The plugin notice p2 is kept, is for c1, and holds the plugin's release: each read off the whole cache."""
    if not mine(step):
        return False
    assert step.term == "for" or step.term in KEEPS, "upgrades_handlers_session takes no Then: %s" % step.text
    noticed(step)
    return None
