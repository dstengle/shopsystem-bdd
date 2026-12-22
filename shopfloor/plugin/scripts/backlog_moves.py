"""The commands that change an item of the backlog (capability backlog), each one commit of that item's file, with a
message naming the item by its label (workflow simplification plan 2, D3, D5)."""
from pathlib import Path

import backlog_provenance
from backlog_items import (
    RATINGS,
    Item,
    Refused,
    commit,
    find,
    items,
    label,
    next_name,
    one_line,
)
from plumbing import shop_files

# The moves of an item's status that a command makes, before -> after: the glossary's transitions of `status` of item
# by `work refine`, `work shape`, `work send-back`, `work refuse`, `work withdraw`, `work answer`, `work ready` and
# `work reopen`, and tracking's operations execution requests (backlog_lifecycle, b578; i1631, decision 0213).
TRANSITIONS = {"work refine": {"idea": "refined"},
               "work shape": {"refined": "shaped"},
               "work send-back": {"refined": "idea", "shaped": "idea"},
               "work refuse": {"idea": "refused", "refined": "refused", "shaped": "refused"},
               "work withdraw": {"idea": "withdrawn", "refined": "withdrawn", "shaped": "withdrawn",
                                 "ready": "withdrawn", "needs-input": "withdrawn"},
               "work answer": {"needs-input": "shaped"},
               "work ready": {"shaped": "ready"},
               "work reopen": {"ready": "shaped"},
               "work allocate": {"ready": "in-batch"},
               "work deliver": {"in-batch": "delivered"},
               "work restore": {"in-batch": "ready"},
               "work suspend": {"in-batch": "needs-input"}}


def text_line(text, what):
    """One line of text for an item's body: a heading's `#` would read as the file's own."""
    text = one_line(text, what)
    if text.startswith("#"):
        raise Refused("the %s starts with #, which would read as a heading" % what)
    return text


def idea(root, title, provenance=None, note=None, origin=None):
    """Write a new item that is `idea` and commit it (r1); adding an idea starts no work. `origin` is the id of what
    the item came from, as backlog_origin's `reference` gives it, which the caller has found to exist (i1878), and
    says its provenance. With none it is `self` when `provenance` says so, else not known; any other is refused, as it is
    worked out and never chosen (items r240-r242)."""
    title = one_line(title, "title")
    if provenance not in (None, backlog_provenance.SELF):
        raise Refused("work idea: the provenance %s is not chosen but worked out from what the item came from: give that "
                      "with --origin; --provenance takes %s alone" % (provenance, backlog_provenance.SELF),
                      names=["provenance"])
    sections = {"Notes": text_line(note, "note")} if note is not None else {}
    name = next_name(root)
    item = Item(name=name, ident="item/%s/%s" % (shop_files.context_path(root), name), title=title, status="idea",
                provenance=None if origin else provenance or backlog_provenance.NOT_KNOWN, origin=origin,
                sections=sections)
    commit(root, item, "work idea: %s idea" % label(item))
    return item


def either(words):
    words = list(words)
    return words[0] if len(words) == 1 else "%s or %s" % (", ".join(words[:-1]), words[-1])


def moved(item, command, change=None, reason=None):
    """Move `item` by its command's row in memory and let `change` write into it, a status the row lacks refused,
    naming it (r3) and the operation's declared `reason` when it has one (items r60-r63); the status it had."""
    row = TRANSITIONS[command]
    if item.status not in row:
        said = "%s: %s is %s; %s takes an item that is %s" % (command, label(item), item.status, command, either(row))
        raise Refused(said + (": %s" % reason if reason else ""), reason=reason, names=["item:%s" % item.name])
    before, item.status = item.status, row[item.status]
    if change is not None:
        change(item)
    return before


# The commands whose move each report the item refers to is told of (items r89, r90, r93, r95; b1095).
TOLD = ("work shape", "work ready", "work withdraw")


def move(root, name, command, change=None, reason=None):
    """Move the item `name` by its command's row (`moved`) and commit it; each report it refers to then told of the
    move when the command is one of `TOLD` (backlog_report_news)."""
    item = find(root, name)
    before = moved(item, command, change, reason)
    commit(root, item, "%s: %s %s -> %s" % (command, label(item), before, item.status))
    if command in TOLD:
        import backlog_report_news
        backlog_report_news.tell(root, item, before, command, item.sections.get("Withdrawn"))
    return item


def add_note(item, note):
    if note is not None:
        from backlog_note import with_note
        with_note(item, note)


def shape(root, name, note=None):
    """`refined` -> `shaped` (items r163), with a line under ## Notes when one is given; an item that is not
    `refined` refused, naming it (r164): an idea is refined first (decision 0213)."""
    note = text_line(note, "note") if note is not None else None
    return move(root, name, "work shape", lambda item: add_note(item, note), reason="item not refined")


def refine(root, name, note):
    """`idea` -> `refined` (items r165), the note that says the context it now holds under ## Notes, the rest of the
    item kept as it was; an item that is not `idea` refused, naming it (r153), and no note refused, naming the option
    (r154)."""
    if note is None:
        item = find(root, name)
        if item.status == "idea":
            raise Refused("work refine: %s takes a note, the --note option, saying the context it holds" % label(item),
                          reason="no note", names=["note"])
    note = text_line(note, "note") if note is not None else None
    return move(root, name, "work refine", lambda item: add_note(item, note), reason="item not an idea")


def send_back(root, name, question):
    """`refined` or `shaped` -> `idea` (items r155), the question kept under ## Question for the person; an item that
    is neither refused, naming it (r156)."""
    question = text_line(question, "question") if question is not None else None

    def write(item):
        if question is None:
            raise Refused("work send-back: %s takes the question, the --question option" % label(item),
                          names=["question"])
        item.sections["Question"] = question
    return move(root, name, "work send-back", write, reason="item not refined or shaped")


def refuse(root, name, reason):
    """`idea`, `refined` or `shaped` -> `refused` (items r157), the reason under ## Refused."""
    reason = text_line(reason, "reason")
    return move(root, name, "work refuse", lambda item: item.sections.__setitem__("Refused", reason))


def withdraw(root, name, reason):
    """`idea`, `refined`, `shaped`, `ready` or `needs-input` -> `withdrawn` (items#r159), the reason under its `## Withdrawn` as
    `work merge` keeps its own (b465)."""
    reason = text_line(reason, "reason")
    return move(root, name, "work withdraw", lambda item: item.sections.__setitem__("Withdrawn", reason))


def reopen(root, name):
    """`ready` -> `shaped` (items#r31), so that its lines can change before `work ready` again; an item that is not
    `ready` refused, naming it (items#r32)."""
    return move(root, name, "work reopen", reason="item not ready")


def answer(root, name, text):
    """`needs-input` -> `shaped` (r16): the question and its answer under ## Answers, and ## Question removed (D17)."""
    text = text_line(text, "answer")

    def write(item):
        question = item.sections.pop("Question", None)
        pair = ("- Q: %s\n  A: %s" % (" ".join(question.split()), text)) if question else "- A: %s" % text
        had = item.sections.get("Answers")
        item.sections["Answers"] = "%s\n%s" % (had, pair) if had else pair
    return move(root, name, "work answer", write)


def ready(root, name):
    """`shaped` -> `ready` (items#r1, r2): refused with every reason the bar gives, so nothing is committed (D8); a
    `ready` item checked again, kept as it is when it passes (items#r35) and refused with the reasons when it does not
    (items#r36); any other item refused, naming it (items#r37). The bar checks a copy of the item with its ids
    renumbered past its capabilities', as the pick does, so ids a merged batch took do not refuse it; the item keeps
    its own ids (items#r66, r67, b648). The bar runs on the item as read; the move then reads the item again, so a
    change another request committed to it while the bar ran is kept (items#r169, r170; i1685), the bar run again
    when that change touched its requirement lines. An item that meets the bar is refused, naming the line, while a
    scenario of a new line of it passes in a scratch copy (items#r246, backlog_scratch). The item and the warnings."""
    import copy

    import backlog_lines
    import backlog_scratch
    import readiness_bar
    import shop_writes
    import spec_grouped
    warnings = []

    def check(item):
        renumbered = copy.deepcopy(item)
        pairs = backlog_lines.renumber(root, renumbered, {})
        reasons, warns = readiness_bar.check(root, renumbered)
        if reasons:
            raise Refused("work ready: %s is not passing:\n%s" % (label(item), "\n".join("  " + r for r in reasons)))
        built, unrun = backlog_scratch.passing(root, renumbered, pairs)      # last, once the bar is met (r246)
        if built:
            raise Refused("work ready: %s holds a line whose scenario passes before it is built:\n%s" % (
                label(item), "\n".join("  " + r for r in built)), reason=backlog_scratch.REASON,
                names=backlog_scratch.names(built))
        warnings[:] = warns + unrun
    item = find(root, name)
    if item.status not in ("shaped", "ready"):
        raise Refused("work ready: %s is %s; work ready takes an item that is shaped or ready" % (
            label(item), item.status))
    spec_grouped.refuse(root, "work ready")
    check(item)
    if item.status == "ready":
        return item, warnings
    checked = item.sections.get("Requirements")

    def again(fresh):
        if fresh.sections.get("Requirements") != checked:
            check(fresh)
    with shop_writes.held(root):      # from the item read again to its commit, never while the bar runs (i1893)
        item = move(root, name, "work ready", again)
    if item.go_ahead == "granted":      # what the next pick checks, as a go-ahead given after it starts it (i1814)
        import batch_warm
        batch_warm.start(Path(root).resolve())      # detached, never waited on
    return item, warnings


CLOSED = ("delivered", "refused", "withdrawn")


def rate(root, name, value=None, urgency=None, size=None):
    """Set each rating given, to one of the glossary's values (r4, D6); an item that is closed keeps its ratings. An
    item from another bounded context or the product (backlog_provenance's `OUTSIDE`) with no urgency, rated with none,
    takes `high-urgency` (items r244)."""
    given = {k: v for k, v in (("value", value), ("urgency", urgency), ("size", size)) if v is not None}
    for key, rating in given.items():
        if rating not in RATINGS[key]:
            raise Refused("work rate: the %s %s is not one of %s" % (key, rating, ", ".join(RATINGS[key])))
    item = find(root, name)
    if not given:
        raise Refused("work rate: %s: give --value, --urgency or --size" % label(item))
    if item.status in CLOSED:
        raise Refused("work rate: %s is %s; work rate takes an item that is not %s" % (label(item), item.status,
                                                                                     either(CLOSED)))
    if item.urgency is None and "urgency" not in given and \
            backlog_provenance.of(root, item) in backlog_provenance.OUTSIDE:
        given["urgency"] = "high-urgency"
    for key, rating in given.items():
        setattr(item, key, rating)
    commit(root, item, "work rate: %s %s" % (label(item), " ".join("%s=%s" % kv for kv in given.items())))
    return item


def cycle(root, name, on):
    """The path from `on` back to `name` over `depends_on`, as names, or None: the cycle a dependency of `name` on
    `on` would close. Each item is visited once, so a cycle written by hand ends the walk."""
    by_name = {i.name: i for i in items(root)}
    stack, seen = [[on]], {on}
    while stack:
        path = stack.pop()
        if path[-1] == name:
            return path
        for nxt in reversed(by_name[path[-1]].depends_on if path[-1] in by_name else ()):
            if nxt not in seen:
                seen.add(nxt)
                stack.append(path + [nxt])
    return None


def depend(root, name, on):
    """Write the dependency of `name` on `on` in `name`'s file (r5): an item there is not, one refused or withdrawn,
    itself, a dependency it already has and one that closes a cycle are refused."""
    item, target = find(root, name), find(root, on)
    if on == name:
        raise Refused("work depend: %s cannot depend on itself" % label(item))
    if target.status in ("refused", "withdrawn"):     # it is never delivered: it would block for good (Q1)
        raise Refused("work depend: %s is %s; %s would be blocked by it for good" % (
            label(target), target.status, label(item)))
    if on in item.depends_on:
        raise Refused("work depend: %s already depends on %s" % (label(item), label(target)))
    path = cycle(root, name, on)
    if path is not None:
        by_name = {i.name: i for i in items(root)}
        raise Refused("work depend: %s on %s closes the cycle %s" % (label(item), label(target), " -> ".join(
            label(by_name[n]) for n in [name] + path)))
    item.depends_on += (on,)
    commit(root, item, "work depend: %s on %s" % (label(item), label(target)))
    return item


def undepend(root, name, on):
    """The dependency of `name` on `on` dropped from its file (plan 4, D27); `on` need not be an item there is. A
    dependency `name` does not have is refused."""
    item = find(root, name)
    if on not in item.depends_on:
        raise Refused("work depend: %s does not depend on %s" % (label(item), on))
    item.depends_on = tuple(d for d in item.depends_on if d != on)
    commit(root, item, "work depend: %s no longer on %s" % (label(item), on))
    return item
