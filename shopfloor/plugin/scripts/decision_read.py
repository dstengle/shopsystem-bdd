"""`shop spec list decisions` and `shop spec read decision <short name>...` (decisions r34, r37, r38, r42-r45, i1782,
i1860), both writing nothing: the operation decisions.list judgement decisions, the design-decisions in force held by
judgement (`judgement`, of which a review brief gives those for any code), each its short name and its summary, in the
order of their numbers, so that an agent is shown the whole list; and the operations decisions.read and decisions.read
short name, the whole text of each design-decision asked for, by its short name, its id, its path or its number,
refused naming each that does not exist, none of them printed. The other forms of `shop spec read` are spec_reading's."""
import re
from pathlib import Path
from typing import NamedTuple

import decision_amend
import spec_reading
from model_parse import decision_files
from plumbing import shop_files
from plumbing.domain_envelope import Response
from plumbing.shop_refused import Refused, RefusedAll


class Judgement(NamedTuple):
    rel: str
    ident: str
    summary: str
    audience: str = ""      # whom it says it is for (r46), which batch_decisions reads

    @property
    def short_name(self):
        return decision_amend.short_name(self.ident)


def number(path):
    """The place of a decision's file among the others: its `<nnnn>`, one of no number after every other."""
    found = re.match(r"(\d+)-", path.name)
    return (0, int(found.group(1)), path.name) if found else (1, 0, path.name)


def judgement(root):
    """The Judgement of each design-decision whose frontmatter has `tier: judgement` and `status: accepted`, a
    superseded or rejected one left out, in the order of their numbers."""
    out = []
    for path in sorted(decision_files(root), key=number):
        data, _ = shop_files.frontmatter(shop_files.read(path, root))
        if data.get("tier") == "judgement" and data.get("status") == "accepted":
            out.append(Judgement(path.relative_to(root).as_posix(), str(data.get("id")),
                                 str(data.get("summary") or "").strip(), str(data.get("audience") or "").strip()))
    return out


def read(root, refs):
    """[(id, text)] of the design-decision each of `refs` names, each once; refused naming every one that names none."""
    out, missing = {}, []
    for ref in dict.fromkeys(refs):
        try:
            path, _, data = decision_amend.found(root, ref, short=True)
            out[str(data.get("id"))] = shop_files.read(path, root)
        except Refused as why:
            missing.append(why)
    if missing:
        raise missing[0] if len(missing) == 1 else RefusedAll(missing)
    return list(out.items())


def cmd_list(args):
    found = judgement(Path(args.root))
    if not args.json:
        for one in found:
            print("%s: %s" % (one.short_name, one.summary))
    return Response("returned", {"decisions": [{"short_name": one.short_name, "summary": one.summary}
                                                for one in found]})


def cmd_read(args):
    if args.what != "decision":
        return spec_reading.cmd(args)
    found = read(Path(args.root), args.decision)
    if not args.json:
        print("\n".join(text for _, text in found), end="")
    return Response("returned", {"decisions": [{"id": ident, "text": text} for ident, text in found]})


def add_parsers(sub):
    listing = sub.add_parser("list", help="list a kind of thing the specification keeps")
    listing.add_subparsers(dest="what", required=True).add_parser(
        "decisions", help="print the short name and the summary of each design-decision in force held by judgement")
    reading = sub.add_parser("read", help="print the whole text of a thing the specification keeps")
    things = reading.add_subparsers(dest="what", required=True)
    things.add_parser("decision", help="print the whole text of each design-decision named").add_argument(
        "decision", nargs="+", metavar="design-decision",
        help="a design-decision's short name (the last part of its id), its id, its path or its number")
    spec_reading.add_parsers(things)


COMMANDS = {"list": cmd_list, "read": cmd_read}
