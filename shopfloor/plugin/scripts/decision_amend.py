"""`work decision --amend <decision>` (decisions r21-r23, b458): the operation decisions.amend, an accepted
design-decision given more enforcers (`--enforced-by`, its `enforced_by`) and foundations (`--rests-on`, its
`rests_on`), each added once after those it names already, or said to be for an audience (`--audience`, its
`audience`, r47, i1861), nothing else of it changed, and the decisions index
rewritten, the two committed together; an amendment whose every id the decision names already completes and changes
no file (b481, r24, r25); a decision whose status is not accepted refused naming it, before anything
is written. A foundation is a universal condition, `U<n>` or its universal-condition id, a live condition of
spec/universal.md: any other refused naming it, here and by `work decision` (`founded`, b172, r29, r30)."""
import re
from pathlib import Path

from model_parse import decision_files, decision_rel
from plumbing import shop_files

KEYS = ("enforced_by", "verified_by", "rests_on", "supersedes", "source")    # the lists' order in a decision's head


def short_name(ident):
    """The short name of a design-decision: the last part of its id, without its kind and context path."""
    return str(ident).rsplit("/", 1)[-1]


def found(root, ref, parameter=None, short=False):
    """(path, its path relative to the root, its frontmatter) of the one decision `ref` names by its id, its path or
    its number, or with `short` by its short name; none, or more than one, refused naming the parameter, or with
    none given the design-decision itself."""
    hits = []
    for path in decision_files(root):
        data, _ = shop_files.frontmatter(shop_files.read(path, root))
        rel = path.relative_to(root).as_posix()
        if ref in (data.get("id"), rel, path.name, path.stem) or (ref.isdigit() and path.name.startswith(ref + "-")) \
                or (short and ref == short_name(data.get("id"))):
            hits.append((path, rel, data))
    if len(hits) != 1:
        raise shop_files.Refused("%s names %s design-decision" % ("{names} " + ref if parameter else "{names}",
                                                                  "no" if not hits else "more than one"),
                                 reason="names no design-decision" if not hits else "names more than one "
                                 "design-decision", names=["parameter:%s" % parameter if parameter
                                                           else "design-decision:%s" % ref])
    return hits[0]


def in_force(rel, data, what):
    """Refused, naming the decision, unless its status is accepted."""
    if data.get("status") != "accepted":
        raise shop_files.Refused("%s (%s) is %s, not accepted: only a design-decision in force is %s"
                                 % (rel, data.get("id"), data.get("status") or "of no status", what),
                                 reason="not accepted", names=["design-decision:%s" % data.get("id")])


def founded(root, foundations):
    """Each foundation refused, naming it, unless it refers to a live universal condition of the context: `U<n>`,
    `universal-condition/u<n>` or the condition's full id (decisions r29, r30)."""
    if not foundations:
        return
    import spec_read
    live = {u.id.lower() for u in spec_read.universal(root)}
    path = shop_files.context_path(root)
    for value in foundations:
        ref = value.strip()
        for prefix in ("universal-condition/%s/" % path, "universal-condition/"):
            ref = ref.removeprefix(prefix)
        if not re.fullmatch(r"[Uu]\d+", ref) or ref.lower() not in live:
            raise shop_files.Refused("{names} refers to no universal condition: a decision rests only on a universal "
                                     "condition (U<n>); name where it came from with --source",
                                     reason="no universal condition", names=["foundation:%s" % value])


def listed(line):
    return [x.strip() for x in line.split(":", 1)[1].strip().strip("[]").split(",") if x.strip()]


def amended(text, additions, audience=None):
    """A decision's text with each list of `additions` ({key: [value]}) extended by the values it lacks, a list it
    has not added after the lists before it in KEYS (else after `tier:`), and its `audience:` the one given, after
    `tier:` where it says none, nothing else changed."""
    head, rest = text[4:].split("\n---\n", 1)
    lines = head.split("\n")
    if audience is not None:
        at = next((i for i, line in enumerate(lines) if line.startswith("audience:")), None)
        if at is None:
            at = next((i for i, line in enumerate(lines) if line.startswith("tier:")), len(lines) - 1) + 1
            lines.insert(at, "")
        lines[at] = "audience: %s" % audience
    for key in KEYS:
        values = additions.get(key) or []
        at = next((i for i, line in enumerate(lines) if line.startswith(key + ":")), None)
        if at is not None:
            have = listed(lines[at])
            lines[at] = "%s: [%s]" % (key, ", ".join(have + [v for v in dict.fromkeys(values) if v not in have]))
        elif values:
            before = [i for i, line in enumerate(lines) for k in ("tier", "audience") + KEYS[:KEYS.index(key)]
                      if line.startswith(k + ":")]
            lines.insert(max(before, default=len(lines) - 1) + 1, "%s: [%s]" % (key, ", ".join(dict.fromkeys(values))))
    return "---\n%s\n---\n%s" % ("\n".join(lines), rest)


def amend(root, decision, enforcers=(), foundations=(), audience=None):
    """The operation decisions.amend: the decision given its enforcers, its foundations and its audience (r47), the
    index rewritten, both committed; the decision's path, relative to the root."""
    root = Path(root)
    path, rel, data = found(root, decision, "design-decision")
    in_force(rel, data, "amended")
    if not enforcers and not foundations and audience is None:
        raise shop_files.Refused("an amendment gives {names}", reason="nothing to amend",
                                 names=["parameter:enforcer", "parameter:foundation", "parameter:audience"])
    for value in [*enforcers, *foundations]:
        if not value.strip() or re.search(r"[\[\],\n\r]", value):
            raise shop_files.Refused("%r is no id: an enforcer or a foundation is one id" % value, reason="not an id",
                                     names=["parameter:enforcer" if value in enforcers else "parameter:foundation"])
    founded(root, foundations)
    before = path.read_text(encoding="utf-8")
    text = amended(before, {"enforced_by": list(enforcers), "rests_on": list(foundations)}, audience)
    if text == before:      # every id named already: the amendment completes and changes nothing (decisions r24, r25)
        return rel
    index = decision_rel(root, "index.md")
    title = next((line[2:] for line in text.splitlines() if line.startswith("# ")), path.stem)

    from model_report import render_decisions

    def put():
        path.write_text(text, encoding="utf-8")
        (root / index).write_text(render_decisions(root), encoding="utf-8")
    shop_files.committed(root, [rel, index], "work decision --amend: %s" % title, put)
    return rel


def enforcing(root, requirement):
    """The line `work line --retires` prints of each design-decision whose `enforced_by` names the requirement it
    retires (drafting r28): its id and path, and the amendment that names the requirement's replacement."""
    root = Path(root)
    out = []
    for path in decision_files(root):
        data, _ = shop_files.frontmatter(shop_files.read(path, root))
        held = data.get("enforced_by") or []
        if requirement in (held if isinstance(held, list) else [held]):
            out.append("%s enforces %s (%s): name what holds it now with `shop work decision --amend %s --enforced-by "
                       "<id>`" % (requirement, data.get("id"), path.relative_to(root).as_posix(), data.get("id")))
    return out
