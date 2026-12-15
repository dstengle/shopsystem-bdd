"""`work refine` and `work send-back` (backlog.refine, backlog.send back; i1631, decision 0213): an idea refined, the
context the person holds written into its notes so that a cold reader could write its lines from the item and the spec
alone, before it is shaped; and a refined or shaped item a shaper has a question on sent back to refinement, an idea
again with the question kept on it for the person."""
import backlog_moves
from backlog_cli import moved


def add_parsers(sub):
    """The two subcommands, beside `work shape`."""
    p = sub.add_parser("refine", help="move an item that is idea to refined, once its notes hold the context the "
                                      "person gave")
    p.add_argument("name")
    p.add_argument("--note", help="a line under the item's ## Notes saying the context it now holds")
    p = sub.add_parser("send-back", help="move an item that is refined or shaped back to idea, with the question for "
                                         "the person")
    p.add_argument("name")
    p.add_argument("--question", help="the question for the person, kept under the item's ## Question")


def cmd_refine(args):
    return moved(backlog_moves.refine(args.root, args.name, args.note))


def cmd_send_back(args):
    return moved(backlog_moves.send_back(args.root, args.name, args.question))


COMMANDS = {"refine": cmd_refine, "send-back": cmd_send_back}
