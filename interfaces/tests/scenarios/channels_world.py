"""What the channels scenarios run against: a context folder that keeps the surface `note-list` and the channel `web`, whose
page `notes` it fills one place of, served at an address as the scenario says. What runs the program on it is in
rules_world and flows_world."""
from types import SimpleNamespace

from surfaces_world import toml

CHANNEL, PAGE, PLACE, SURFACE = "web", "notes", "list", "note-list"
ADDRESS = "http://127.0.0.1:8000/notes"


class World:
    def __init__(self, root):
        self.root = root
        self.served = SimpleNamespace(answers=True, loads=True)     # does the address answer, and its page load?
        self.states = [{"kind": "filled", "shows": ["note", "note.status"], "offers": ["notes.remove"]},
                       {"kind": "empty", "shows": [], "offers": []}]
        self.paged = True                                           # does the channel have its page?
        self.channel = CHANNEL
        self.named = {}     # what a scenario's names (p1, f1, c1) stand for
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
        return "\n".join(['purpose = "The notes, in a browser."', "[[pages]]", 'name = "%s"' % PAGE,
                          'address = "%s"' % ADDRESS, "[[pages.places]]", 'name = "%s"' % PLACE,
                          'surface = "%s"' % SURFACE]) + "\n"

    def faults(self):
        """The lines of the faults a failed check gives."""
        return [line for line in self.run.stdout.splitlines() if line.startswith("- ")]

    def why(self):
        """What a check that did not pass gives as why: its first fault, or its refusal."""
        return self.faults()[0] if self.run.returncode == 1 else self.run.stderr
