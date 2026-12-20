"""The audit check `work batch done` runs itself (i1464, batches r443), where the task's context keeps a step vocabulary
of its own, `vocab.py` among its scenario tests (a context bound with plain pytest-bdd keeps none, and its tests alone
say what is unbound): a step of one of the item's scenarios with no handler refuses the finish, naming the step and
the `step with no handler` reason, and an audit that could not run refuses it with the `audit check breaking` reason and
its traceback (r521, i1768). A dependency's scenarios are not read, whose steps may be unbound in this workspace.

`unhandled` runs `shop features vocab --check` in the workspace over a copy of each of the item's features that holds
the item's scenarios alone, each on its own line of the feature: a whole feature can take most of a minute to read."""
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from batch_command import interpreter
from batch_git import SCRIPTS
from plumbing import layout
from plumbing.shop_files import Refused

UNHANDLED = "step with no handler"
BREAKING = "audit check breaking"       # the audit itself could not run in the task's workspace (r521)
CHECK = "shop features vocab --check"


def own(text, ids):
    """The feature `text` with every line blank but its first and those of the scenarios tagged with one of `ids`
    (`r<n>`), or None when it holds no such scenario."""
    wanted, kept, inside, any_ = {"@%s" % i for i in ids}, [], False, False
    for line in text.splitlines():
        if line.strip().startswith("@"):
            inside = bool(wanted & set(line.split()))
            any_ = any_ or inside
        kept.append(line if inside or not kept else "")
    return "\n".join(kept) + "\n" if any_ else None


def unhandled(root, tree, ids, prefix="work batch done"):
    """[(feature, line, step, why)] of each step of the scenarios of the requirement ids `ids` that the context at
    `tree` has no handler for, the feature relative to it; none where the context keeps no step vocabulary."""
    tree = Path(tree).resolve()
    lay = layout.located(tree)
    if not (lay.scenarios / "vocab.py").is_file():
        return []
    with tempfile.TemporaryDirectory(prefix="audit-") as folder:
        copies = {}
        for cap in sorted({i.split("#")[0] for i in ids}):
            feature = lay.feature(cap)
            text = own(feature.read_text(encoding="utf-8"), [i.split("#")[1] for i in ids if i.startswith(cap + "#")]
                       ) if feature.is_file() else None
            if text is not None:
                copy = Path(folder) / feature.name
                copy.write_text(text, encoding="utf-8")
                copies[str(copy)] = lay.relative(feature)
        return _audited(root, tree, lay, copies, prefix) if copies else []


def _audited(root, tree, lay, copies, prefix):
    """The steps the audit of the features `copies`, {its path: the feature it is of}, names. Refused when it could not
    run, as when a handler file fails to import, naming the audit check and its last lines, the failure (r521)."""
    done = subprocess.run([str(interpreter(root) or sys.executable), str(SCRIPTS / "shop"), "features", "vocab", "--check",
                           "--json", "--tests", str(lay.scenarios), "--root", str(tree), *copies],
                          cwd=tree, capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    try:
        said = json.loads(done.stdout)
    except ValueError:
        said = {"outcome": "broken"}
    if said["outcome"] not in ("passed", "failed"):
        why = "\n".join((done.stderr.strip() or done.stdout.strip()).splitlines()[-20:])
        raise Refused("%s: %s: the audit of the steps in %s (`%s`) could not run:\n%s" % (
            prefix, BREAKING, tree, CHECK, why), reason=BREAKING, names=["audit check:%s" % CHECK, "failure:%s" % why])
    found = []
    for line in str(said.get("content") or "").splitlines():
        path = next((p for p in copies if line.startswith(p + ":")), None)
        match = re.match(r"(\d+): (.*) \| (.*)$", line[len(path) + 1:]) if path else None
        if match:
            found.append((copies[path], int(match[1]), match[2], match[3]))
    return found


def refuse(root, tree, ids, branch, said):
    """Refused when a step of one of the item's scenarios has no handler, naming each such step (r443)."""
    found = unhandled(root, tree, ids, said)
    if found:
        steps = dict.fromkeys(step for _, _, step, _ in found)
        raise Refused("%s: %s: the item's scenarios on %s have a step with no handler: %s" % (
            said, UNHANDLED, branch, "; ".join("%s:%d: %s | %s" % one for one in found)),
            reason=UNHANDLED, names=["step:%s" % step for step in steps])
