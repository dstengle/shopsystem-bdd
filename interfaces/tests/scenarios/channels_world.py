"""What the channels scenarios run against: a context folder that keeps the surface `note-list` and the channel `web`, whose
page `notes` it fills one place of, and the program run on it with a fake of the port drawings, which draws the page as
the scenario says it is drawn."""
import contextlib
import io
from types import SimpleNamespace

import channels
from drawings import NoBrowser, Node, NotLoaded, NotReachable
from surfaces_world import toml

CHANNEL, PAGE, PLACE, SURFACE = "web", "notes", "list", "note-list"
ADDRESS = "http://127.0.0.1:8000/notes"
BROWSER, PACKAGE = "sketcher", "sketcher-installer"
# Each element of the surface: how the channel says it is drawn, and what is drawn of it.
DRAWN = {
    "note": ({"role": "link", "pattern": "note-[0-9]+"}, Node("link", "note-12", (Node("text", "note-12"),))),
    "note.status": ({"role": "text", "pattern": "kept|removed"}, Node("text", "kept")),
    "notes.remove": ({"role": "button", "label": "Remove"}, Node("button", "Remove")),
}


class FakeDrawings:
    """The port: a browser that is there or not, and one page, served at an address that answers or not, which finishes
    loading or not."""

    def __init__(self):
        self.browser = self.answers = self.loads = True
        self.page = None
        self.asked = []

    def draw(self, address):
        self.asked.append(address)
        if not self.browser:
            raise NoBrowser(BROWSER, PACKAGE, "not found")
        if not self.answers:
            raise NotReachable("connection refused")
        if not self.loads:
            raise NotLoaded("too slow")
        return self.page


class World:
    def __init__(self, root):
        self.root = root
        self.drawings = FakeDrawings()
        self.states = [{"kind": "filled", "shows": ["note", "note.status"], "offers": ["notes.remove"]},
                       {"kind": "empty", "shows": [], "offers": []}]
        self.said = {name: said for name, (said, _) in DRAWN.items()}       # what the channel says of each element
        self.inside = {name: node for name, (_, node) in DRAWN.items()}     # what is drawn in the place
        self.outside = [Node("link", "Home")]                               # and beside it
        self.place_drawn = True
        self.paged = True                                                   # does the channel have its page?
        self.channel = CHANNEL
        self.page = PAGE
        self.named = {}     # what a scenario's names (p1, e1, c1) stand for
        self.kind = None    # the kind the page was last checked with
        self.run = None

    def write(self, folder, name, text):
        path = self.root / folder / (name + ".toml")
        path.parent.mkdir(exist_ok=True)
        path.write_text(text)

    def surface(self):
        out = ['context = "notes"', 'purpose = "Shows the notes the person keeps."']
        for state in self.states:
            out += ["", "[[states]]"] + ["%s = %s" % (key, toml(value)) for key, value in state.items()]
        return "\n".join(out) + "\n"

    def channel_text(self):
        if not self.paged:
            return 'purpose = "The notes, in a browser."\n'
        out = ['purpose = "The notes, in a browser."', "[[pages]]", 'name = "%s"' % PAGE,
               'address = "%s"' % ADDRESS, "[[pages.places]]",
               'name = "%s"' % PLACE, 'surface = "%s"' % SURFACE, 'role = "main"']
        for name, said in self.said.items():
            out += ["[[pages.places.elements]]", 'element = "%s"' % name]
            out += ["%s = %s" % (key, toml(value)) for key, value in said.items()]
        return "\n".join(out) + "\n"

    def drawing(self):
        place = [Node("main", "", (Node("list", "", tuple(self.inside.values())),))] if self.place_drawn else []
        return Node("document", "Notes", (Node("navigation", "", tuple(self.outside)), *place))

    def check(self, kind="filled"):
        self.kind = kind
        self.write("surfaces", SURFACE, self.surface())
        self.write("channels", CHANNEL, self.channel_text())
        self.drawings.page = self.drawing()
        self.run = run(self.root, self.drawings, self.channel, self.page, ADDRESS, kind)
        return self.run

    def faults(self):
        """The lines of the faults a failed check gives."""
        return [line for line in self.run.stdout.splitlines() if line.startswith("- ")]

    def why(self):
        """What a check that did not pass gives as why: its first fault, or its refusal."""
        return self.faults()[0] if self.run.returncode == 1 else self.run.stderr


def run(root, drawings, channel=CHANNEL, page=PAGE, address=ADDRESS, kind="filled"):
    """`channels check` run on the context folder with the port given: its exit and its output."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = channels.main(["--root", str(root), "check", "--channel", channel, "--page", page, "--address", address,
                              "--kind", kind], drawings)
    return SimpleNamespace(returncode=code, stdout=out.getvalue(), stderr=err.getvalue())
