"""features/handoffs.feature (b1191), beside conversation_handlers.py: the handoffs, batches, items, epics and live
directives the Givens name written into the scenario's repository, `work handoff` run (hand off, `--taken`, and
`--hook`, the SessionStart hook), and the handoff it wrote or changed read back.

Each handler takes a step only in a scenario of the handoffs capability (`mine`). A handoff or an earlier handoff a
Given gives a status is written, numbered in the order the Givens name them (`handoff-1`, ...); one with no status is
the one the session hands off, written by the run. A batch bN is `batch-N`, an item iN `bN`, an epic eN `epic-N`.
The run's store (`CLAUDE_CONFIG_DIR`) has Claude Code's installed plugin at INSTALLED."""
import json
import re
import sys
from pathlib import Path

import batch_plan
import epic
import handoff
from plumbing import layout, plugin_home


def _module(name):
    """The handler module vocab loaded from the file `name`, found among the loaded modules by its file's name."""
    return next(m for key, m in list(sys.modules.items()) if key.startswith("shop_handlers_")
                and Path(getattr(m.__spec__, "origin", None) or "").name == name)


C = _module("conversation_handlers.py")
B, W, local, talk = C.B, C.W, C.local, C.talk
INSTALLED = "9.9.9"
SUMMARY = "Summary of %s: batch-278 runs; next, merge it once the person has looked."
PLURAL = {"handoff": "handoffs", "batch": "batches", "item": "items", "epic": "epics"}
NOT = {"handoff": "taken", "batch": "building", "item": "ready"}


def mine(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "handoffs"


def world(step):
    return step.context.setdefault("handoffs", {"handoffs": {}, "batches": {}, "items": {}, "epics": {},
                                                "held": {}, "absent": set()})


@local("GivenK")
def given_thing(step):
    """`a handoff h1`, `an earlier handoff e1`, `a batch b1`, `an item i1`, `an epic e1`; a session or a summary is
    only named."""
    if not mine(step) or step.kind not in ("handoff", "earlier handoff", "batch", "item", "epic", "session",
                                           "summary"):
        return False
    table = {"earlier handoff": "handoff"}.get(step.kind, step.kind)
    if table in PLURAL:
        world(step)[PLURAL[table]].setdefault(step.names[0], None)
    return None


@local("GivenK_A")
def given_status(step):
    """`the status of the K x is v`; `... is not v`, another value (NOT's)."""
    if not mine(step) or step.kind not in ("handoff", "batch", "item", "epic"):
        return False
    value = step.values[0].strip("`")
    if " is not " in step.text:
        value = NOT[step.kind] if NOT[step.kind] != value else "open"
    world(step)[PLURAL[step.kind]][step.names[0]] = value
    return None


@local("GivenDoes")
def epic_holds(step):
    if not mine(step) or step.term != "holds":
        return False
    world(step)["held"].setdefault(step.names[0], []).append(step.names[1])
    return None


@local("GivenDoesNot")
def not_held_or_absent(step):
    """`the epic e1 does not hold the item i3`: it is in no epic; `the handoff h1 does not exist`: no file."""
    if not mine(step):
        return False
    if step.term == "exist":
        world(step)["absent"].add(step.names[0])
    return None


def number(name):
    return int(re.sub(r"^\D+", "", name))


def written(step):
    """{the scenario's name: handoff-<n>} of each handoff a Given gave a status, in the order the Givens name them."""
    return {name: "handoff-%d" % at for at, name in enumerate(
        [n for n, s in world(step)["handoffs"].items() if s is not None], 1)}


def handoff_name(step, name):
    """The handoff a step names: a written one's, one that does not exist `handoff-1`, else the one the run kept."""
    if name in written(step):
        return written(step)[name]
    if name in world(step)["absent"]:
        return "handoff-1"
    return step.context["kept"]


def prepare(step):
    """Every handoff, batch, item, epic and directive the Givens named written, and the store's installed plugin."""
    B.index(step)
    w, root = world(step), step.repo
    for name, status in w["items"].items():
        B.write_item(step, name, status=status or "ready")
    for name, status in w["batches"].items():
        task = batch_plan.Task("t1", B.ident(next(iter(w["items"]), "i9")), "pending", "batch-%d-b9" % number(name))
        found = batch_plan.Batch("batch-%d" % number(name), "batch/ex.com/prod/ctx/batch-%d" % number(name),
                                 status or "building", "main", "0" * 40, "batch-%d" % number(name), None, [task])
        path = root / batch_plan.rel_of(root, found.name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(batch_plan.render(found))
    for name, status in w["epics"].items():
        found = epic.Epic("epic-%d" % number(name), "epic/ex.com/prod/ctx/epic-%d" % number(name), status or "draft",
                          "Title of %s" % name, "Goal of %s." % name, [], [B.ident(i) for i in w["held"].get(name, [])])
        path = layout.located(root).epics / ("%d.md" % number(name))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(epic.render(found))
    for name, at in written(step).items():
        found = handoff.Handoff(at, "handoff/ex.com/prod/ctx/%s" % at, w["handoffs"][name], "2026-12-06", "0.1.0",
                                "0.1.0", 0, "## Summary\n\nWords of %s: carry on with the batch.\n" % name)
        path = layout.located(root).handoffs / ("%d.md" % number(at))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(handoff.render(found))
    if talk(step).get("directives"):
        _module("conversation_handlers_directives.py").prepare(step)
    plugins = C.store(step) / "plugins"
    plugins.mkdir(parents=True, exist_ok=True)
    (plugins / "installed_plugins.json").write_text(json.dumps({"version": 2, "plugins": {"shopfloor@shopfloor": [
        {"scope": "user", "version": INSTALLED}]}}))


@local("WhenRuns")
def when_handoff(step):
    """`work handoff --hook` (a session that starts: the SessionStart hook), `work handoff --taken handoff-<n>`, and
    `work handoff "<summary>"`."""
    if not mine(step) or step.term != "`work handoff`":
        return False
    prepare(step)
    options = dict(getattr(step, "options", None) or ())
    if "`--hook`" in options:
        C.hook(step, "SessionStart", "handoff", {"session_id": "s", "hook_event_name": "SessionStart",
                                                  "source": "startup"})
        return None
    if "`--taken`" in options:
        target = handoff_name(step, step.names[-1])
        step.context["kept"] = target
        B.run_work(step, "handoff", "--taken", target, env=C.env(step))
        return None
    summaries = [n for n in step.names if n not in world(step)["handoffs"] and n != step.names[0]]
    talk(step)["summary"] = SUMMARY % (summaries[0] if summaries else "the session")
    B.run_work(step, "handoff", talk(step)["summary"], env=C.env(step))
    kept = re.search(r"\b(handoff-\d+) kept\b", step.context["result"].stdout)
    step.context["kept"] = kept.group(1) if kept else None
    return None


def read(step, name):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    at = handoff_name(step, name)
    assert at, (step.text, done.stdout)
    return handoff.find(step.repo, at)


def kept(step):
    """The handoff the run kept, its file in the run's commit."""
    found = read(step, None if not step.context.get("kept") else step.context["kept"])
    B.in_commits(step, handoff.rel_of(step.repo, found.name))
    return found


def epic_counted(step, told):
    """`the number of items in the epic e1 whose status is (not) v`: the epic's line of the handoff gives that number,
    counted from the statuses the Givens gave the epic's items (handoffs#r11)."""
    w, value = world(step), step.values[-1].strip("`")
    statuses = [w["items"].get(name) or "ready" for name in w["held"].get(step.names[0], [])]
    want = sum(1 for s in statuses if (s != value) == (" is not " in told))
    words = "not delivered" if " is not " in told else value
    line = re.search(r"^- epic-%d \".*$" % number(step.names[0]), kept(step).body, re.MULTILINE)
    assert line and re.search(r"\b%d %s\b" % (want, words), line.group(0)), (step.text, want, kept(step).body)


@local("ThenDoes")
def handoff_does(step):
    """`work` writes the handoff hN (in its commit), sets the status of a handoff, writes the number of live
    directives, this plugin, this installed plugin, the number of items of a started epic not delivered or withdrawn;
    the handoff hN holds the summary, the batch, the item, the epic; the session runs this plugin."""
    if not mine(step):
        return False
    if step.term == "refuse":
        done = step.context["result"]
        assert done.returncode == 1 and done.stderr.startswith("work handoff: "), (step.text, done.stderr)
        return None
    if step.term == "name":
        done = step.context["result"]
        assert re.search(r"\b%s\b" % handoff_name(step, step.names[0]), done.stderr), (step.text, done.stderr)
        return None
    told = (step.nps or [""])[0]
    if step.term == "set":
        found = read(step, step.names[0])
        assert found.status == step.values[-1].strip("`"), (step.text, found.status)
        B.in_commits(step, handoff.rel_of(step.repo, found.name))
    elif step.term == "write" and told.startswith("the handoff "):
        found = read(step, step.names[0])
        B.in_commits(step, handoff.rel_of(step.repo, found.name))
        if step.names[0] not in written(step):
            assert found.status == "open", (step.text, found.status)
    elif step.term == "write" and told.startswith("the number of directives"):
        live = sum(1 for s in talk(step).get("directives", {}).values() if s == "live")
        found = kept(step)
        assert found.directives == live and "%d directives are live" % live in found.body, (step.text, found)
    elif step.term == "run" or told == "this plugin":
        version = json.loads(plugin_home.MANIFEST.read_text())["version"]
        assert kept(step).plugin == version, (step.text, version)
    elif told == "this installed plugin":
        assert kept(step).installed == INSTALLED, step.text
    elif step.term == "write" and told.startswith("the number of items in the epic "):
        epic_counted(step, told)
    elif step.term == "holds":
        body = kept(step).body
        thing = step.names[1]
        if told.startswith("the summary"):
            assert talk(step)["summary"] in body, (step.text, body)
        elif told.startswith("the batch"):
            assert re.search(r"^- batch-%d \(" % number(thing), body, re.MULTILINE), (step.text, body)
        elif told.startswith("the item"):
            section = body.split("### Waiting on the person", 1)[1].split("###", 1)[0]
            assert re.search(r"^- %s \"" % B.ident(thing), section, re.MULTILINE), (step.text, body)
        else:
            assert re.search(r"^- epic-%d \"" % number(thing), body, re.MULTILINE), (step.text, body)
    else:
        return False
    return None


@local("ThenPrints")
def handoff_printed(step):
    """The SessionStart hook printed the open handoff: its line naming it and the take-up, and its summary."""
    if not mine(step):
        return False
    done = step.context["result"]
    assert done.returncode == 0, done.stderr
    at = handoff_name(step, step.names[0])
    assert "--taken %s" % at in done.stdout and "# %s" % at in done.stdout, (step.text, done.stdout)
    assert "Words of %s" % step.names[0] in done.stdout, (step.text, done.stdout)
    return None
