"""Handlers of checking's scenarios of a retired capability (r185-r188, b101), each a `work_queue_world.local` that
takes only a step of their groups (`mine`). The world is the domain-model fixture (old_folder_handlers' `build`),
which `spec check` passes, with the capability c1 `shelves` written beside notebook at the When: its frontmatter
`status: retired` when a Given says so, `retired_by: design-decision/shelves-retired` and the decision d1 of that
id when a design-decision retires it, its Behaviour the requirement `shelves#r1` when a Given says it has the
requirement r1, else only retired ids; in g187 `replaced_by: [racks]`, the capability c1 of that scenario `racks`,
which the specification does not hold, c2 being `shelves`.

The When runs `spec check` on the world before c1 is written too (`runs` checks it passes). The Thens read its exit
and its output: a file problem of `shelves` that names the capability or the requirement."""
import sys
from pathlib import Path

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
GROUPS = ("g185", "g186", "g187", "g188")
NAME, OTHER, SLUG = "shelves", "racks", "shelves-retired"
NAMES = {"g185": NAME, "g186": "%s#r1" % NAME, "g187": NAME}
CAPABILITY = ("---\nid: capability/example.org/fixture/domain-model/shelves\nkind: capability\ntitle: Shelves\n"
              "narrator: the person\ngroup: service\nmodule: notes\nspecifies: service notes\nlanguage: codified-2\n"
              "%sretired: [%s]\nunbuilt: []\n---\n\n# Shelves\n\n## Purpose\n\nShelves.\n\n## Behaviour\n%s")
LINE = "\n### [g1] A note added is kept\n- [r1] When the person adds a note, the notes service shall keep the note.\n"
DECISION = ("---\nid: design-decision/example.org/fixture/domain-model/%s\nkind: design-decision\n"
            "summary: \"Shelves are no longer kept.\"\ndate: 2026-12-06\nstatus: accepted\ntier: judgement\n---\n\n"
            "# Shelves retired\n\n## Decision\n\nShelves are no longer kept.\n" % SLUG)


def _old_folder():
    """old_folder_handlers, loaded after this file by name."""
    return next(m for m in list(sys.modules.values())
                if str(getattr(m, "__file__", "") or "").endswith("/old_folder_handlers.py"))


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "checking":
        return None
    return next((g for g in GROUPS if g in found.tags), None)


def world(step):
    return step.context.setdefault("retired capability", {"retired": False, "decided": False, "held": False})


def given(step):
    """a capability c1 (c2), a requirement r1, a design-decision d1; what holds of them: kept for the When."""
    if group(step) is None:
        return False
    w = world(step)
    if "is `retired`" in step.text:
        w["retired"] = True
    elif "design-decision d1 retires" in step.text:
        w["decided"] = True
    elif "has the requirement r1" in step.text:
        w["held"] = True
    return None


def _write(repo, w, replaced):
    lay = layout.located(repo)
    head = ("status: retired\n" if w["retired"] else "") + \
        ("retired_by: design-decision/%s\n" % SLUG if w["decided"] else "") + \
        ("replaced_by: [%s]\n" % OTHER if replaced else "")
    lay.capability(NAME).write_text(CAPABILITY % (head, "" if w["held"] else "g1, r1", LINE if w["held"] else ""))
    if w["decided"]:
        lay.decisions.mkdir(parents=True, exist_ok=True)
        (lay.decisions / ("0001-%s.md" % SLUG)).write_text(DECISION)


def runs(step):
    if group(step) is None or step.term != "`spec check`":
        return False
    _old_folder().build(step.repo)
    before = step.run("spec", "check")
    assert before.returncode == 0, before.stdout + before.stderr
    _write(step.repo, world(step), group(step) == "g187")
    step.context["retired_check"] = step.run("spec", "check")


def then_ends(step):
    """the specification service fails this check: `spec check` exits 1."""
    if group(step) is None or "retired_check" not in step.context:
        return False
    done = step.context["retired_check"]
    assert done.returncode == 1, done.stdout + done.stderr


def then_passes(step):
    """the specification service completes this request (g188): `spec check` passes."""
    if group(step) is None or "retired_check" not in step.context:
        return False
    done = step.context["retired_check"]
    assert done.returncode == 0 and done.gave("passed"), done.stdout + done.stderr


def then_does(step):
    """the specification service names the capability c1 (c2) or the requirement r1, in a file problem of
    `shelves`."""
    if group(step) is None or "retired_check" not in step.context:
        return False
    done = step.context["retired_check"]
    if step.term in ("fail", "fails"):
        return then_ends(step)
    rel = layout.located(step.repo).relative(layout.located(step.repo).capability(NAME))
    found = [line for line in done.stdout.splitlines() if line.startswith("file: %s: " % rel)]
    assert any(NAMES[group(step)] in line for line in found), done.stdout + done.stderr
    return None


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot", "GivenCode"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsErr")(then_ends)
W.local("ThenExitsOk")(then_passes)
W.local("ThenDoes")(then_does)
