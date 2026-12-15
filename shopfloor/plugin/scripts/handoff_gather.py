"""What a handoff gathers by itself when a session hands off (capability handoffs, b1191): the plugin the session runs
and the one Claude Code has installed (`plugins`), and the body of the handoff (`in_flight`): the session's summary,
then the number of live directives, the plugins, the batches neither merged nor abandoned, the items waiting on the
person (`needs-input`) and each started epic with its numbers of items not delivered and withdrawn."""
import json

import backlog_items
import batch_plan
import directive
import epic
from plumbing import plugin_home
from plumbing.migrate_write import top_level
from plumbing.transcripts import store_dir

UNKNOWN = "unknown"
CLOSED_BATCH = ("merged", "abandoned")


def _manifest():
    try:
        return json.loads(plugin_home.MANIFEST.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def installed_version(root, name):
    """The version of the plugin `name` Claude Code has installed for the repository at `root`: an entry of its
    `plugins/installed_plugins.json` for the repository or a folder above it, else the user's; None when none."""
    try:
        data = json.loads((store_dir() / "plugins" / "installed_plugins.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    entries = [e for key, found in (data.get("plugins") or {}).items() if key.split("@", 1)[0] == name
               for e in (found if isinstance(found, list) else []) if isinstance(e, dict)]
    top = top_level(root)
    here = [e for e in entries if e.get("projectPath") and top is not None
            and (str(top) + "/").startswith(str(e["projectPath"]).rstrip("/") + "/")]
    user = [e for e in entries if e.get("scope") == "user"]
    chosen = (here or user or [None])[0]
    return str(chosen["version"]) if chosen and chosen.get("version") else None


def plugins(root):
    """(the version of the plugin the session runs, the version Claude Code has installed), `unknown` for one not
    found."""
    manifest = _manifest()
    running = str(manifest.get("version") or UNKNOWN)
    return running, installed_version(root, manifest.get("name") or "shopfloor") or UNKNOWN


def _restart(plugin, installed):
    if UNKNOWN in (plugin, installed) or plugin == installed:
        return "the plugin this session runs: %s; installed: %s" % (plugin, installed)
    return "the plugin this session runs: %s; installed: %s, which a restarted session runs" % (plugin, installed)


def counts(found, by_name):
    """A started epic's numbers as a handoff gives them (handoffs#r11): its items whose status is not `delivered` (an
    item the backlog no longer holds among them) and its items whose status is `withdrawn`."""
    statuses = [by_name[name].status if name in by_name else None for name in found.items]
    return "%d not delivered, %d withdrawn" % (sum(1 for s in statuses if s != "delivered"),
                                               sum(1 for s in statuses if s == "withdrawn"))


def in_flight(root, summary, plugin, installed):
    """(the number of live directives, the handoff's body): the summary under `## Summary`, then `## In flight`."""
    items = backlog_items.items(root)
    by_name = {i.name: i for i in items}
    live = sum(1 for d in directive.directives(root) if d.status == "live")
    out = ["## Summary", "", summary, "", "## In flight", "",
           "- %d directive%s live: `shop work directives`" % (live, " is" if live == 1 else "s are"),
           "- %s" % _restart(plugin, installed), ""]
    batches = [b for b in batch_plan.batches(root) if b.status not in CLOSED_BATCH]
    out += ["### Open batches", ""] + ["- %s (%s): %s" % (b.name, b.status, ", ".join(
        backlog_items.label(by_name[t.item]) if t.item in by_name else t.item for t in b.tasks)) for b in batches]
    out += ["- none"] if not batches else []
    waiting = [i for i in items if i.status == "needs-input"]
    out += ["", "### Waiting on the person", ""] + ["- %s" % backlog_items.label(i) for i in waiting]
    out += ["- none"] if not waiting else []
    started = [e for e in epic.epics(root) if e.status == "started"]
    out += ["", "### Started epics", ""]
    out += ["- %s: %s" % (epic.label(e), counts(e, by_name)) for e in started]
    out += ["- none"] if not started else []
    return live, "\n".join(out) + "\n"
