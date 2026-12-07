"""`work handoff` (capability handoffs, b1191), added to `work` by conversation_cli: `work handoff "<summary>"` hands
off (a new open handoff with what is in flight, each earlier open one superseded), `--taken handoff-<n>` takes up the
open handoff a session started from, and `--hook` prints what the SessionStart hook does."""
import sys

import handoff
from plumbing import layout, shop_layout
from plumbing.shop_files import Refused


def add_parsers(sub):
    p = sub.add_parser("handoff", help="hand off to the next session: the summary and what is in flight kept as "
                                       ".shop/handoffs/<n>.md, the SessionStart hook showing it until it is taken up")
    p.add_argument("summary", nargs="?", help="the session's summary: what it was doing, what was settled, the next "
                                              "step and what it asked the person")
    p.add_argument("--taken", metavar="HANDOFF", help="take up the open handoff handoff-<n> this session started from")
    p.add_argument("--hook", action="store_true", help="the SessionStart hook: the newest open handoff under one "
                                                       "line, nothing when none is open, never failing")


def refused(why):
    print("work handoff: %s" % why, file=sys.stderr)
    return 1


def run(args):
    if args.hook:
        try:
            text = handoff.hook_text(layout.context_folder())
        except Exception:  # noqa: BLE001  (a hook never fails a session's start)
            return 0
        if text:
            print(text)
        return 0
    if (args.summary is None) == (args.taken is None):
        return refused("give the summary or --taken handoff-<n>, one of them")
    try:
        root = shop_layout.recorded(args.root)
        if args.taken is not None:
            found = handoff.take_up(root, args.taken)
            print("%s taken" % found.name)
            return 0
        found, earlier = handoff.hand_off(root, args.summary)
    except Refused as why:
        return refused(why)
    print("%s kept in %s%s" % (found.name, handoff.rel_of(root, found.name),
                               "; superseded: %s" % ", ".join(h.name for h in earlier) if earlier else ""))
    return 0


COMMANDS = {"handoff": run}
