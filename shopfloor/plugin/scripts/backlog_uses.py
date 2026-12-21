"""The options each kind of piece of `work line` uses (drafting r176, b510): one table over every kind, `USES`, and the
one check of a request against it, made before anything is read or written (`refuse_unused`). What a piece needs of the
options it does use (a `--move-model` its `--into`) is its own module's to say."""
import backlog_serves
from backlog_items import Refused

# each kind of piece by its option's argparse dest, in the order cmd_line dispatches them, with the options it uses
USES = {
    "capability": ("narrator", "group", "module", "port", "text"),
    "expose": (), "withhold": (), "drop_adapter": (),
    "pack": ("term",),
    "move_model": ("into",), "move_term": (),
    "import_pack": (), "module_import": ("into",),
    "remove_model": ("into",), "reword_model": ("into", "text"),
    "remove_term": ("into",), "reword_term": ("into", "text"),
    "remove_universal": (), "remove_upstream": (), "remove_given": (),
    "replace_universal": ("text",), "replace_upstream": ("text",), "replace_given": ("text",),
    "reinstate_model": (), "reinstate_term": (), "remove_import": (),
    "retire_model": ("into",), "retire_term": (), "retire_module": (),
    "serves": ("into", "group", "in_group", "text"),        # beside a requirement line; of a held one, none (`_uses`)
    "graph": (), "remove_graph": (),
    "relied_on_by": ("into", "group", "in_group", "retires", "text"),
    "shared": ("term",),
    "retirement_list": (),
    "no_line": ("into", "retires"),
    "reword": ("text",), "remove": (),
    "term": ("into",), "relation": ("into",), "given": ("into",), "model": ("into",),
    "universal": ("retires",), "upstream": (), "recodify": (),
    "text": ("into", "group", "in_group", "retires"),       # an --in is refused naming the group it is not (i1769)
}
PARAMETERS = tuple(dict.fromkeys([*USES, *(option for uses in USES.values() for option in uses)]))
SPELLED = {"in_group": "--in", "import_pack": "--import", "text": "text"}
LINE_ONLY = {"group": "--group and --in take a requirement line", "in_group": "--group and --in take a requirement line",
             "retires": "--retires takes a requirement line or --universal"}


def spelled(option):
    return SPELLED.get(option) or "--" + option.replace("_", "-")


def _given(args, option):
    return getattr(args, option, None) not in (None, False)


def _uses(args, piece):
    """The options the piece uses: `--serves <cap>#r<n> <job>`, which dedicates a requirement held already, none."""
    if piece == "serves" and backlog_serves.REQUIREMENT.match(args.serves[0]):
        return ()
    return USES[piece]


def refuse_unused(args):
    """The kind of piece `work line` was given, None when it was given none; refused, naming each, when an option is
    given that the piece does not use."""
    piece = next((kind for kind in USES if _given(args, kind)), None)
    if piece is None:
        return None
    uses = _uses(args, piece)
    unused = [option for option in PARAMETERS if option != piece and option not in uses and _given(args, option)]
    if not unused:
        return piece
    why = [LINE_ONLY[option] for option in unused if option in LINE_ONLY]
    if any(option in USES and option != "text" for option in unused):
        why.append("a run writes one piece: take one of them")
    raise Refused("work line: %s takes no %s%s" % (
        "a requirement line" if piece == "text" else spelled(piece), ", ".join(map(spelled, unused)),
        "".join("; " + w for w in dict.fromkeys(why))),
        reason="piece parameter the piece does not use", names=["piece parameter:%s" % option for option in unused])
