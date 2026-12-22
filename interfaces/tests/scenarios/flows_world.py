"""What the scenarios of a channel's flows run against, beside channels_world: a flow of the channel `web`, from the page
`notes` to the done page `removed` by one step, and two more pages the channel has and the flow does not."""
import contextlib
import io
from types import SimpleNamespace

import channels
from channels_world import CHANNEL, PAGE, SURFACE
from surfaces_world import toml

FLOW, TASK, STEP = "tidy-up", "Remove a note", "remove-it"
OPERATION, ABSENT = "notes.remove", "notes.share"       # what the surface of each page offers, and what none does
DONE, OTHER, MISSING = "removed", "drafts", "archive"   # a page the flow has not, and one the channel has not
BESIDE = "note-list-beside"     # the surface of the two more pages, so that the page `notes` alone has the other
MORE = '[[pages]]\nname = "%s"\n[[pages.places]]\nname = "list"\nsurface = "' + BESIDE + '"\nrole = "main"\n'
KEPT = '[[pages.places]]\nname = "beside"\nsurface = "' + BESIDE + '"\nrole = "complementary"\n'


class Flows:
    """The flow the channel of `world` has, and the check of its flows, which draws no page."""

    def __init__(self, world):
        self.world = world
        self.kept = True
        self.entry, self.done = PAGE, [DONE]
        self.steps = [self.step(STEP, PAGE, DONE)]
        self.added = []             # the names of the steps a scenario adds to that one
        self.unplaced = None        # the name of the page that has no place
        self.surface_kept = True    # does the surface of the page `notes` exist?
        self.surface_formed = True  # and is it of the surface form?
        self.checked = False

    @staticmethod
    def step(name, leaves, enters, operation=OPERATION):
        return {"name": name, "leaves": leaves, "enters": enters, "operation": operation}

    def add(self, leaves, enters):
        self.added.append("step-%d" % (len(self.steps) + 1))
        self.steps.append(self.step(self.added[-1], leaves, enters))

    def pages(self):
        """The pages the flow has."""
        return {self.entry, *self.done, *(step[end] for step in self.steps for end in ("leaves", "enters"))}

    def text(self):
        out = ["[[flows]]", 'name = "%s"' % FLOW, 'entry = "%s"' % self.entry, "done = %s" % toml(self.done),
               "[flows.task]", 'name = "%s"' % TASK, 'outcome = "The note is no longer kept."']
        for step in self.steps:
            out += ["[[flows.steps]]"] + ["%s = %s" % (key, toml(value)) for key, value in step.items()]
        return "\n".join(out) + "\n"

    def channel_text(self):
        web = self.world.channel_text()
        if not (self.surface_kept and self.surface_formed):
            web += KEPT     # the operation is still offered on the page, so that its other surface is the one fault
        pages = {PAGE: web, DONE: MORE % DONE, OTHER: MORE % OTHER}
        if self.unplaced:
            pages[self.unplaced] = pages[self.unplaced].partition("[[pages.places]]")[0]
        return "".join(pages.values()) + (self.text() if self.kept else "")

    def check(self):
        self.world.write("surfaces", BESIDE, self.world.surface())
        if self.surface_kept:
            self.world.write("surfaces", SURFACE, self.world.surface() if self.surface_formed else "purpose = ")
        self.world.write("channels", CHANNEL, self.channel_text())
        self.checked = True
        self.world.run = run_flows(self.world.root, self.world.channel)
        return self.world.run


def run_flows(root, channel=CHANNEL):
    """`channels check flows` run on the context folder, with no browser for it to ask: its exit and its output."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = channels.main(["--root", str(root), "check", "flows", "--channel", channel])
    return SimpleNamespace(returncode=code, stdout=out.getvalue(), stderr=err.getvalue())
