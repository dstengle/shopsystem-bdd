"""drafting's requirements with their own title, in no group (r155-r164, i1760): in readiness_world's codified spec,
work-queue written with no groups (`TITLED`; r157 leaves it in groups), the item written at the When with the block the
scenario's Givens say it holds, one `work line` run on it, and the Thens read the item's whole block of the capability
as committed (`AFTER`). "Not keep the requirement group" is that block holding no `#### [g<n>]` heading. Each a
`local` handler that takes a step of one of those scenarios (`mine`) and returns False on any other."""
import re
import sys

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
B = sys.modules["shop_backlog_world"]
R = sys.modules["shop_readiness_world"]
local = W.local
CAP, JOB, ITEM = R.CAPABILITY, "start-work", "i1"
LIVE_TITLE, TITLE = "Starting a proposed initiative starts it", "Abandoning a started initiative"
LIVE = "### [r1] %s\n%s\n" % (LIVE_TITLE, "When the person runs `work start` on an initiative, `work` shall start it.")
DATA = "the file `notes.md` holds:\n  The first line."
FENCED = "\n\n```given\n%s\n```" % DATA
NEW_CAPABILITY, NARRATOR, PURPOSE = "notes", "the person", "Keeping the notes."


def own(rid, title, line, head="", given=""):
    """The item's block of work-queue with one requirement in no group."""
    return "### %s\n\n%s#### [%s] %s\n%s%s" % (CAP, head, rid, title, line, given)


SERVES = "serves: [r5 %s]\n\n" % JOB
HELD = own("r5", TITLE, R.PASSING)
# each requirement's: the item's block before the run (None: none), what `work line <item>` takes, the block after
CASES = {
    "r155": (None, ["--into", CAP, "--group", TITLE, R.PASSING], own("r2", TITLE, R.PASSING)),
    "r156": ("### %s\n\nnarrator: %s\ngroup: service\npurpose: %s" % (NEW_CAPABILITY, NARRATOR, PURPOSE),
             ["--into", NEW_CAPABILITY, "--group", TITLE, R.PASSING],
             "### %s\n\nnarrator: %s\ngroup: service\npurpose: %s\n\n#### [r1] %s\n%s" % (
                 NEW_CAPABILITY, NARRATOR, PURPOSE, TITLE, R.PASSING)),
    "r157": (None, ["--into", CAP, "--group", TITLE, R.PASSING],
             "### %s\n\n#### [g4] %s\n- [r5] %s" % (CAP, TITLE, R.PASSING)),
    "r158": (HELD, ["--into", CAP, "--given", "r5", DATA], own("r5", TITLE, R.PASSING, given=FENCED)),
    "r159": (HELD, ["--serves", "%s#r5" % CAP, JOB], own("r5", TITLE, R.PASSING, SERVES)),
    "r160": (own("r5", TITLE, R.PASSING, SERVES), ["--reword", "%s#r5" % CAP, R.LINE],
             own("r5", TITLE, R.LINE, SERVES)),
    "r161": (HELD, ["--reword", "%s#r5" % CAP, R.LINE], own("r5", TITLE, R.LINE)),
    "r162": (own("r5", TITLE, R.PASSING, given=FENCED), ["--reword", "%s#r5" % CAP, R.LINE],
             own("r5", TITLE, R.LINE, given=FENCED)),
    "r163": (own("r5", TITLE, R.PASSING, given=FENCED) + "\n\n#### [r6] Another\n%s" % R.LINE,
             ["--remove", "%s#r5" % CAP], own("r6", "Another", R.LINE)),
    "r164": (None, ["--retires", "%s#r1" % CAP, R.LINE],
             own("r2", LIVE_TITLE, R.LINE, "retired: [r1]\nretires: [r2 r1]\n\n")),
}


def mine(step):
    """The id of r155-r164 whose scenario the step is of, or None."""
    if sys.modules["vocab"].origin(step.request.node) != "drafting":
        return None
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return next((tag for tag in (found.tags if found is not None else ()) if tag in CASES), None)


@local("GivenK")
@local("GivenDoes")
@local("GivenDoesNot")
def given(step):
    """What the capability and the item hold: written at the When, as the scenario's case says."""
    return None if mine(step) else False


def ungroup(step):
    """The fixture's work-queue with its one live requirement r1 in no group."""
    path = layout.located(step.repo).capability(CAP)
    path.write_text(re.sub(r"(?ms)^## Behaviour\n.*?(?=^## )", lambda _: "## Behaviour\n\n%s\n" % LIVE,
                           path.read_text()))


@local("WhenRuns")
@local("WhenRequests")
def drafted(step):
    """`work line <item> ...` with what the case gives it."""
    case = mine(step)
    if not case:
        return False
    before, args, _ = CASES[case]
    R.codify(step)
    if case != "r157":
        ungroup(step)
    B.write_item(step, ITEM, status="shaped", **({"sections": {"Requirements": before}} if before else {}))
    B.run_work(step, "line", B.ident(ITEM), *args, **R.NO_INPUT)
    return None


@local("ThenDoes")
@local("ThenDoesNot")
def kept(step):
    """The item's `## Requirements`, as committed, is the case's one block: the requirement with its title, line,
    job, given block and retired id, and no group beside it."""
    case = mine(step)
    if not case:
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    rel = step.context["items"][ITEM]
    text = W.git(step.repo, "show", "HEAD:%s" % rel)
    assert not W.git(step.repo, "status", "--porcelain", "--", rel).strip(), step.text
    held = re.search(r"(?ms)^## Requirements\n(.*?)(?=^## |\Z)", text)
    assert held is not None and held.group(1).strip() == CASES[case][2], (step.text, text)
    return None
