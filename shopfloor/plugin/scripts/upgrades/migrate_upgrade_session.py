"""`migrate status --hook`, what is said when a session starts: to the session, the next step of its own context
(upgrades r22-r24, r28, r65, r66) and each other context of the shop with an upgrade pending; to the person, by the
hook's `systemMessage`, each context of the shop on a release before the plugin's (r104, r105, i1885), wherever in the
shop the session starts. That the person was told of a release that asks nothing of them is a plugin notice, a file
named by the release under `${XDG_CACHE_HOME:-~/.cache}/shopsystem-bdd/notices/<sha of the context folder>/` (r106): no
file of the repository is changed."""
import hashlib
import json
import os
import sys
from collections import namedtuple
from pathlib import Path

from plumbing import layout, plugin_home, shop_layout
from plumbing.migrate_write import context_root
from plumbing.shop_refused import Refused

from upgrades import migrate_upgrade as upgrades
from upgrades import migrate_upgrade_notice

SHOP = plugin_home.SCRIPTS / "shop"
Behind = namedtuple("Behind", "folder names release steps")     # a context on a release before the plugin's


def session_text(root):
    """What a session is told of its own context: with no .shop/, the next step; else behind or ahead."""
    if not layout.located(root).shop.is_dir():
        return ("This repository is not set up for the shopfloor plugin. Tell the person the next step: say \"Set up "
                "this repository for the plugin\" to have this session set it up, or type /tutorial for the tutorial.\n")
    if held := upgrades.no_version(root):
        return "Tell the person that %s.\n" % upgrades.refusal(held, root)
    here, there = upgrades.repository_version(root), upgrades.plugin_version()
    if upgrades.number(here) > upgrades.number(there):
        return ("This repository is on plugin version %s, above the plugin's %s: tell the person to update the plugin.\n"
                % (here, there))
    steps = upgrades.pending(root)     # told what a query returns (r66)
    if not steps:
        return ""
    return migrate_upgrade_notice.offer(here, there, [upgrades.step_line(s) for s in steps], SHOP)


def contexts(root):
    """{context folder: the names the shop file lists it by} of every context of the shop the context folder `root` is
    in, `root` itself with no name when no shop file lists it."""
    top = layout.top_level(root)
    try:
        listed = shop_layout.listed(top) if top is not None else {}
    except Refused:     # a shop file out of its form lists nothing
        listed = {}
    found = {}
    for name, folder in listed.items():
        found.setdefault(folder.resolve(), []).append(name)
    if not listed or layout.holds_context(root):
        found.setdefault(Path(root).resolve(), [])
    return found


def behind(root):
    """Each context of the shop on a release before the plugin's; one not set up, or whose files do not read, is none."""
    out, there = [], upgrades.number(upgrades.plugin_version())
    for folder, names in contexts(root).items():
        try:
            if not layout.located(folder).shop.is_dir() or upgrades.no_version(folder):
                continue
            here = upgrades.repository_version(folder)
            if upgrades.number(here) < there:
                out.append(Behind(folder, names, here, upgrades.pending(folder)))
        except (Refused, OSError):
            continue
    return out


def notice(folder, release):
    """The file of the plugin notice that the person was told of the plugin's `release` for the context folder."""
    base = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "shopsystem-bdd" / "notices"
    return base / hashlib.sha256(os.fsencode(Path(folder).resolve())).hexdigest()[:32] / release


def keep(folder, release):
    """Keep a plugin notice; a cache that cannot be written keeps none, and the person is told again."""
    path = notice(folder, release)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("%s\n" % folder, encoding="utf-8")
    except (OSError, UnicodeEncodeError):
        pass


def person_line(context, there):
    """What the person is told of a context behind the plugin's release `there`."""
    who = ", ".join(context.names) or "this repository"
    if context.steps:
        return ("shopfloor: an upgrade is needed for %s, on release %s while the plugin is on %s: ask for the upgrade to "
                "have this session run it." % (who, context.release, there))
    return ("shopfloor: the plugin is on release %s, and %s on %s: nothing is to be done." % (there, who, context.release))


def other_line(context, there):
    """What a session is told of another context of the shop with an upgrade pending, so it can run it when asked."""
    return ("The bounded context %s of this shop is on plugin version %s and the plugin is on %s. Only on the person's yes, "
            "run `shop migrate upgrade` (python3 %s migrate upgrade) in %s: it commits every upgrade step in one commit and "
            "pushes that commit.\n" % (", ".join(context.names) or context.folder.name, context.release, there, SHOP,
                                       context.folder))


def run():
    """The SessionStart hook: the session's text alone as plain text, with the person's beside it as the hook's JSON."""
    root = context_root(layout.start_folder())
    if root is None:
        return 0
    there, late = upgrades.plugin_version(), behind(root)
    once = [c for c in late if not c.steps and not notice(c.folder, there).is_file()]
    told = [c for c in late if c.steps or c in once]
    try:
        own = shop_layout.recorded(root)     # a shop folder: its record context's (b1020)
        text = session_text(own)
    except Refused:     # a shop folder with no record context: the person is told of its contexts all the same
        if not late:
            raise
        own, text = root, ""
    text += "".join(other_line(c, there) for c in late if c.steps and c.folder != Path(own).resolve())
    if not told:
        sys.stdout.write(text)
        return 0
    said = {"systemMessage": "\n".join(person_line(c, there) for c in told)}
    if text:
        said["hookSpecificOutput"] = {"hookEventName": "SessionStart", "additionalContext": text}
    print(json.dumps(said), flush=True)
    for context in once:     # once said: a session that fails before it says so tells the person again
        keep(context.folder, there)
    return 0
