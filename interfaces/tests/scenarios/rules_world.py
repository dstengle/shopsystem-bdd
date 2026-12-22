"""What the scenarios of a channel's standing rules run against, beside channels_world: the registry of the channel `web` and
a fake of the port accessibility, which finds on the page what the scenario says it finds."""
import contextlib
import io
from types import SimpleNamespace

import channels
from accessibility import Finding, NoChecker, not_run_in
from channels_world import CHANNEL, PAGE
from drawings import NotLoaded, NotReachable
from surfaces_world import toml

REGISTRY = "rules/%s.toml" % CHANNEL
PACK, RULE, OTHER = "sample-pack", "image-named", "page-titled"
REMARKED = "one-way-back"       # a rule from a remark
# What is said where the checker runs each rule and finds nothing.
HOLD = "the standing rules of the channel `%s` hold on each of its pages\n%s" % (
    CHANNEL, "".join("holds: the standing rule `%s`\n" % rule for rule in (RULE, OTHER)))
CHECKER, PACKAGE = "auditor", "auditor-installer"
WHAT = "An image has a name: img.logo"
FRAME = "iframe.advert"
INNER = "object.map"        # a frame in FRAME


class FakeChecker:
    """The port: a checker that is there or not, and what it finds on the page, whose address answers or not and which
    finishes loading or not."""
    pack = PACK

    def __init__(self, drawings):
        self.exists = True
        self.drawings = drawings
        self.found = []
        self.closed = []        # each frame of the page it cannot run in: the selectors of its path
        self.asked = []

    def ready(self):
        if not self.exists:
            raise NoChecker(CHECKER, PACKAGE, "not found")

    def findings(self, address, rules):
        self.asked.append((address, rules))
        self.ready()
        if not self.drawings.answers:
            raise NotReachable("connection refused")
        if not self.drawings.loads:
            raise NotLoaded("too slow")
        return (*self.found, *(not_run_in(*path) for path in self.closed))


class Rules:
    """The registry the channel of `world` has, and the check of its standing rules."""

    def __init__(self, world):
        self.world = world
        self.checker = FakeChecker(world.drawings)
        self.kept = True
        self.waivers = []       # each a table of the registry
        self.remarked = []      # the id of each rule from a remark, which the checker does not run

    def find(self, definite, rule=RULE, what=WHAT, frame=""):
        self.checker.found.append(Finding(rule, what, definite, frame))

    def waive(self, rule=RULE, page=PAGE, **reason):
        self.waivers.append({"rule": rule, "page": page, **reason})

    def text(self):
        out = ["[[packs]]", 'name = "%s"' % PACK, "rules = %s" % toml([RULE, OTHER])]
        for rule in self.remarked:
            out += ["[[rules]]", "id = %s" % toml(rule), 'holds = "Each page has one way back."', 'quote = "quote-1"']
        for waiver in self.waivers:
            out += ["[[waivers]]"] + ["%s = %s" % (key, toml(value)) for key, value in waiver.items()]
        return "\n".join(out) + "\n"

    def check(self):
        self.world.write("channels", CHANNEL, self.world.channel_text())
        if self.kept:
            self.world.write("rules", CHANNEL, self.text())
        self.world.run = run_rules(self.world.root, self.checker, self.world.channel)
        return self.world.run

    def lines(self, start):
        """What each line of the output that begins with `start` says after it."""
        return [line.removeprefix(start) for line in self.world.run.stdout.splitlines() if line.startswith(start)]


def run_rules(root, checker, channel=CHANNEL):
    """`channels check rules` run on the context folder with the port given: its exit and its output."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = channels.main(["--root", str(root), "check", "rules", "--channel", channel], checker=checker)
    return SimpleNamespace(returncode=code, stdout=out.getvalue(), stderr=err.getvalue())
