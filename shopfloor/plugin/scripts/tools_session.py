"""The SessionStart hook's word on the grammar tools (`shop tools probe --hook`, b1085): in a repository that holds an
index file, a grammar tool (`gf`, `pgf`, `gf-rgl`) missing or at a version the plugin does not pin is said with the
install command, for the session to run itself, without asking the person; on a platform the install refuses (anything
but Linux x86_64 and macOS on Apple silicon, tools_grammar's `check_platform`), with the platform note in its place
(b1122); nothing is said otherwise, and nothing is changed: the probe reads versions alone, with no download and no
compile."""
import tools_grammar
from plumbing import layout, shop_layout
from plumbing.shop_refused import Refused

GRAMMAR = ("gf", "pgf", "gf-rgl")
WITHOUT_ASKING = "without asking the person"
PLATFORM_NOTE = ("they are installed on Linux x86_64 and on macOS on Apple silicon only: work in a devcontainer, or %s"
                 % tools_grammar.BY_HAND)


def pins():
    """The version each grammar tool is pinned at: a version of `gf` that starts with it, the others equal to it."""
    return {"gf": tools_grammar.GF_VERSION, "pgf": tools_grammar.WHEELS["pgf"], "gf-rgl": tools_grammar.RGL_RELEASE}


def off(grammar):
    """'<tool> missing' or '<tool> <version>, not <pin>' for each grammar tool that is not at its pin."""
    out = []
    for name, pin in pins().items():
        version = grammar.get(name)
        if version is None:
            out.append("%s missing" % name)
        elif not (version == pin or name == "gf" and version.startswith(pin + ".")):
            out.append("%s %s, not %s" % (name, version, pin))
    return out


def holds_index(start):
    """Whether the repository the folder `start` is in holds an index file: the context folder of `start`, else at
    its top level (a shop folder) any context folder its shop file lists."""
    try:
        found = layout.found(start)
        folders = [found] if found else shop_layout.contexts(layout.top_level(start) or start)
        return any(layout.located(folder).index.is_file() for folder in folders)
    except Refused:
        return False


def note(start=None):
    """The hook's lines, or none."""
    if not holds_index(start or layout.start_folder()):
        return []
    try:
        grammar, _ = tools_grammar.probed()
    except Refused:
        return []
    behind = off(grammar)
    if not behind:
        return []
    try:
        tools_grammar.check_platform()
    except Refused:     # the install would be refused: the platform they need, in place of the install command
        return ["The grammar tools are not at their pins (%s), and %s." % ("; ".join(behind), PLATFORM_NOTE)]
    return ["The grammar tools are not at their pins (%s): run `%s` now, %s."
            % ("; ".join(behind), tools_grammar.install_command(), WITHOUT_ASKING)]


def cmd_hook(_args):
    """The hook's lines printed; any error exits 0 silently, as a SessionStart hook's must not stop a session."""
    try:
        lines = note()
    except Exception:  # noqa: BLE001  (a hook never breaks a session start)
        lines = []
    for line in lines:
        print(line)
    return 0
