"""A handoff (capability handoffs, b1191): what a session hands off to the next, kept as `.shop/handoffs/<n>.md` and
named `handoff-<n>`. It holds the session's own summary and what the shop knows is in flight when it is written (the
batches neither merged nor abandoned, the items waiting on the person, the started epics with their items not
delivered, the number of live directives, and the plugin the session runs beside the one Claude Code has installed,
what a restart is for). It is `open` until a session takes it up (`taken`), or until a newer handoff is kept
(`superseded`). The SessionStart hook shows the newest open one (`hook_text`); it reads the handoff files alone, with
the standard library and plumbing, so it runs under any `python3`. The file reads back as it was written
(`parse(render(h), rel) == h`)."""
import datetime
import re
from dataclasses import dataclass
from pathlib import Path

from plumbing import layout, shop_files, shop_layout
from plumbing.migrate_write import top_level
from plumbing.shop_files import Refused

STATUSES = ("open", "taken", "superseded")
HOOK_LINE = ("A session handed off to the next: start from %s below, tell the person you have, and once you have "
             "acted on it take it up with `shop work handoff --taken %s`.")


@dataclass
class Handoff:
    name: str
    ident: str
    status: str
    date: str
    plugin: str         # the release of the plugin the session that wrote it ran
    installed: str      # the release Claude Code has installed, which a session started now runs
    directives: int     # the number of live directives
    body: str           # the summary and what was in flight, as written


def is_handoff(name):
    return re.fullmatch(r"handoff-[1-9]\d*", str(name)) is not None


def number(name):
    return int(name.split("-", 1)[1])


def shown(root):
    lay = layout.of(root)
    return lay.relative(lay.handoffs)


def rel_of(root, name):
    lay = layout.of(root)
    return lay.relative(lay.handoffs / ("%d.md" % number(name)))


def names(root):
    """The `handoff-<n>` of each file of the handoffs folder, by number; a `.md` file named otherwise is refused."""
    found = []
    for path in layout.of(root).handoffs.glob("*.md"):
        if not re.fullmatch(r"[1-9]\d*", path.stem):
            raise Refused("%s: the file name is not <n>.md" % layout.of(root).relative(path))
        found.append("handoff-%s" % path.stem)
    return sorted(found, key=number)


def handoffs(root):
    return [find(root, name) for name in names(root)]


def find(root, name):
    """The handoff `name`; refused naming it when it has no file."""
    if not is_handoff(name) or not (Path(root) / rel_of(root, name)).is_file():
        raise Refused("there is no handoff %s in %s/" % (name, shown(root)))
    rel = rel_of(root, name)
    found = parse(shop_files.read(Path(root) / rel, root), rel)
    if found.name != name:
        raise Refused("%s: id %s does not end in %s" % (rel, found.ident, name))
    return found


def render(found):
    head = ["id: %s" % found.ident, "kind: handoff", "status: %s" % found.status, "date: %s" % found.date,
            "plugin: %s" % found.plugin, "installed: %s" % found.installed, "directives: %d" % found.directives]
    return "---\n%s\n---\n\n# %s\n\n%s" % ("\n".join(head), found.name, found.body)


def parse(text, rel):
    """The handoff of a file's text; any other shape is refused as `<rel>: <field> ...`."""
    data, body = shop_files.frontmatter(text)
    ident = data.get("id")
    if not isinstance(ident, str) or not re.fullmatch(r"handoff/.+/handoff-[1-9]\d*", ident):
        raise Refused("%s: id %r is not handoff/<context path>/handoff-<n>" % (rel, ident))
    if data.get("kind") != "handoff":
        raise Refused("%s: kind %r is not handoff" % (rel, data.get("kind")))
    if data.get("status") not in STATUSES:
        raise Refused("%s: status %r is not one of %s" % (rel, data.get("status"), ", ".join(STATUSES)))
    for key in ("date", "plugin", "installed"):
        if data.get(key) in (None, ""):
            raise Refused("%s: %s is missing" % (rel, key))
    if not re.fullmatch(r"\d+", str(data.get("directives"))):
        raise Refused("%s: directives %r is not a number" % (rel, data.get("directives")))
    name = ident.rsplit("/", 1)[1]
    title = "# %s\n\n" % name
    if not body.startswith(title):
        raise Refused("%s: title: the file does not start with # %s" % (rel, name))
    return Handoff(name, ident, data["status"], str(data["date"]), str(data["plugin"]), str(data["installed"]),
                   int(data["directives"]), body[len(title):])


def _put(root, found):
    target = Path(root) / rel_of(root, found.name)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render(found), encoding="utf-8")


def hand_off(root, summary):
    """`work handoff "<summary>"`: a new open handoff holding the summary and what is in flight (handoff_gather), each
    open one before it superseded, in one commit."""
    import handoff_gather
    if not (summary or "").strip():
        raise Refused("the summary is empty: give what you were doing, what was settled, the next step and what you "
                      "asked the person")
    earlier = [h for h in handoffs(root) if h.status == "open"]
    name = "handoff-%d" % (max(map(number, names(root)), default=0) + 1)
    plugin, installed = handoff_gather.plugins(root)
    live, body = handoff_gather.in_flight(root, summary.strip(), plugin, installed)
    found = Handoff(name, "handoff/%s/%s" % (shop_files.context_path(root), name), "open",
                    datetime.datetime.now(datetime.UTC).date().isoformat(), plugin, installed, live, body)
    for h in earlier:
        h.status = "superseded"

    def put():
        for h in [*earlier, found]:
            _put(root, h)
    told = " (%s superseded)" % ", ".join(h.name for h in earlier) if earlier else ""
    shop_files.committed(root, [rel_of(root, h.name) for h in [*earlier, found]], "handoff: %s%s" % (name, told), put)
    return found, earlier


def take_up(root, name):
    """`work handoff --taken handoff-<n>`: an open handoff a session started from marked taken, committed."""
    found = find(root, name)
    if found.status != "open":
        raise Refused("%s is %s, not open; only an open handoff is taken up" % (name, found.status))
    found.status = "taken"
    shop_files.committed(root, [rel_of(root, name)], "handoff: %s taken" % name, lambda: _put(root, found))
    return found


def newest_open(root):
    return next((h for h in reversed(handoffs(root)) if h.status == "open"), None)


def hook_text(cwd):
    """What the SessionStart hook prints at the top level of the cwd's repository: HOOK_LINE and the newest open
    handoff as written; nothing when none is open or outside a repository with `.shop/`, `work handoff: <why>` for
    a refusal; at a shop folder whose shop file names a record context, that context's."""
    root = top_level(cwd)
    if root is not None:
        root = shop_layout.recorded(root)
    if root is None or not layout.located(root).shop.is_dir():
        return ""
    try:
        found = newest_open(root)
    except Refused as why:
        return "work handoff: %s" % why
    if found is None:
        return ""
    return "%s\n\n%s" % (HOOK_LINE % (found.name, found.name), render(found).rstrip("\n"))
