"""drafting's plugin pack imported and model element and term retired on an item (drafting r73-r77, r121, b672,
b790), in a context with a domain model (tests/scripts/fixtures/domain-model/'s spec, the module notes). Each a `local` handler that takes a
step of those scenarios (`mine`) and returns False on any other: the pack p1 the plugin's `time` (`calendar`, which the
plugin has no pack of, when a Given says it does not exist), the model line m1 notes' `object tag` (`object folder`,
which notes does not declare, when a Given says the domain model does not hold it), the term t1 shared's `the person`
(`shelf`, which no layer holds, when a Given says no module holds it); the item, written at the When, holding a line of
notebook; `work line --import`, `--into notebook --retire-model` or `--retire-term` run on it; and the Thens read the
item back, as committed, or the refusal and what it names."""
import re
import shutil
import sys
from pathlib import Path

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
B = sys.modules["shop_backlog_world"]
local = W.local
TAGS = {"r73", "r74", "r75", "r76", "r77", "r121", "r137", "r144", "r145", "r146"}
FIXTURE = Path(__file__).resolve().parents[1] / "scripts" / "fixtures" / "domain-model" / "spec"
BLOCK = ("### notebook\n\n#### [g10] An active note archived is kept\n- [r10] While a note is `active`, when the person "
         "archives the note, the notes service shall keep the note.")
HELD = {"p1": "time", "m1": "object tag", "t1": "the person"}
ABSENT = {"p1": "calendar", "m1": "object folder", "t1": "shelf"}
KEPT = {"p1": ("### imports", "- pack `time`"), "m1": ("### retirements", "- model line `object tag` in notes"),
        "t1": ("### retirements", "- term `the person → actor the person` in shared")}
# a term that means no element (r137, b1205): an entry of notes with no arrow, as the 0.38.0 upgrade leaves a verb's
BARE = "- **sort** (verb, action): the person orders the notes. Forms: sorts, sorted. Frame: <actor> sorts the notes."
# a term of the same word with an arrow, written after the bare one (r144, b1634): `sort →` names the bare one alone
ARROWED = "- **sort** (verb, action) → operation notes.sort. Forms: sorts, sorted. Frame: <actor> sorts <note>."
WORDED = re.compile(r"\bthe term (t\d+) has the word w\d+")
FLAGS = {"--import": [], "--retire-model": ["--into", "notebook"], "--retire-term": []}
NAMED = re.compile(r"\b(?:pack|model line|term) ([pmt]\d+)")
# the model line m1 specifies the operation o1 (r145, r146, i1638): notes' `archive`, or `forget`, which notes' service
# does not declare, when a Given says the domain model does not hold the operation
SPECIFIES = re.compile(r"\bthe model line (m\d+) specifies the operation (o\d+)")
OPERATION = {True: "operation notes.archive", False: "operation notes.forget"}


def mine(step):
    """True when the step is of drafting's scenarios of r73-r77, r121, r137 and r144."""
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return sys.modules["vocab"].origin(step.request.node) == "drafting" and found is not None \
        and bool(TAGS & set(found.tags))


def _world(step):
    """{absent: the packs, model lines and terms there are none of}, the fixture's spec copied once."""
    world = step.context.get("retiring")
    if world is None:
        shutil.copytree(FIXTURE, step.repo / "spec", dirs_exist_ok=True)
        world = step.context["retiring"] = {"absent": set()}
    return world


@local("GivenK")
def given_named(step):
    """a pack p1, a model line m1, a term t1, a word w1: HELD's unless a Given says there is none (the word `sort`)."""
    if not mine(step) or step.kind not in ("pack", "model line", "term", "word", "operation"):
        return False
    _world(step)
    return None


@local("GivenDoes")
def given_operation(step):
    """the model line m1 specifies the operation o1: m1 the operation's line, `operation notes.<name>`."""
    found = SPECIFIES.search(step.text) if mine(step) else None
    if found is None:
        return False
    _world(step).setdefault("operations", {})[found.group(1)] = found.group(2)
    return None


@local("GivenDoes")
def given_bare(step):
    """the term t1 means no element: `sort`, an entry of notes with no arrow, in its place."""
    if not mine(step) or step.term != "mean" or "means no element" not in step.text:
        return False
    world = _world(step)
    world["bare"] = NAMED.search(step.text).group(1)
    vocabulary = layout.located(step.repo).vocabulary / "notes.md"
    vocabulary.write_text(vocabulary.read_text().rstrip("\n") + "\n" + BARE + "\n")
    return None


@local("GivenDoes")
def given_worded(step):
    """the term t1 has the word w1: of a term that does not mean no element, ARROWED after the bare entry, written at
    the When."""
    if not mine(step) or not WORDED.search(step.text):
        return False
    _world(step).setdefault("worded", set()).add(WORDED.search(step.text).group(1))
    return None


def _arrowed(step, world):
    """ARROWED written after the bare entry when a term other than the bare one has its word."""
    if world.get("worded", set()) - {world.get("bare")}:
        vocabulary = layout.located(step.repo).vocabulary / "notes.md"
        vocabulary.write_text(vocabulary.read_text().rstrip("\n") + "\n" + ARROWED + "\n")
        world["homonym"] = True


@local("GivenDoesNot")
@local("GivenDoes")
def given_absent(step):
    """the pack p1 does not exist, this domain model does not hold the model line m1, no module holds the term t1:
    ABSENT's in its place."""
    found = re.search(r"\b(?:pack|model line|term|operation) ([pmto]\d+)", step.text)
    if not mine(step) or step.term not in ("holds", "hold", "exist", "exists") or not found:
        return False
    _world(step)["absent"].add(found.group(1))
    return None


def _named(world, name):
    """What the request names: the bare term by its word, or by `sort →` when another entry has its word; a model line
    that specifies an operation, `operation notes.archive` (`operation notes.forget` when the model does not hold it)."""
    if name == world.get("bare"):
        return "sort →" if world.get("homonym") else "sort"
    if name in world.get("operations", {}):
        return OPERATION[world["operations"][name] not in world["absent"]]
    return (ABSENT if name in world["absent"] else HELD)[name]


def _kept_line(world, name):
    """(the block's head, the item's line) of the retirement of `name`: of the bare term, its word alone."""
    if name in world.get("operations", {}):
        return "### retirements", "- model line `%s` in notes" % _named(world, name)
    return ("### retirements", "- term `sort` in notes") if name == world.get("bare") else KEPT[name]


@local("WhenRuns")
def retire(step):
    """`work line <item> --import <p1>`, `--into notebook --retire-model <m1>` or `--retire-term <t1>` (the request
    re-keyed by the CLI contract)."""
    options = {code.strip("`") for code, _ in getattr(step, "options", ()) or ()}
    flag = next((f for f in FLAGS if f in options), None)
    if not mine(step) or flag is None:
        return False
    world = _world(step)
    _arrowed(step, world)
    item = re.search(r"\bthe item (i\d+)", step.text).group(1)
    name = NAMED.search(step.text).group(1)
    step.context["declared"] = item
    B.write_item(step, item, status="shaped", sections={"Requirements": BLOCK})
    world["before"] = (step.repo / step.context["items"][item]).read_text()
    B.run_work(step, "line", B.ident(item), *FLAGS[flag], flag, _named(world, name))
    return None


def _item_text(step):
    return (step.repo / step.context["items"][step.context["declared"]]).read_text()


@local("ThenDoes")
def kept(step):
    """the drafting service refuses this request: an error exit that is no usage error, the item unchanged; names the
    pack p1 (model line m1, term t1): the output names it; the item i1 imports or holds it, the drafting service keeps
    it or the item: its line in the item's `### imports` or `### retirements` block, committed."""
    if not mine(step):
        return False
    done, world = step.context["result"], _world(step)
    if step.term == "refuse":
        assert done.returncode != 0 and "usage:" not in done.stderr, (done.stdout, done.stderr)
        assert _item_text(step) == world["before"], _item_text(step)
        return None
    found = NAMED.search(step.text)
    name = found.group(1) if found else next(n for n in KEPT if n not in world["absent"] and _held(step, n))
    if step.term == "name":
        assert _named(world, name) in done.stdout + done.stderr, (done.stdout, done.stderr)
        return None
    assert done.returncode == 0, (done.stdout, done.stderr)
    rel = step.context["items"][step.context["declared"]]
    text = _item_text(step) if step.term in ("holds", "hold", "imports", "import") else \
        W.git(step.repo, "show", "HEAD:%s" % rel)
    assert not W.git(step.repo, "status", "--porcelain", "--", rel).strip(), step.text
    head, line = _kept_line(world, name)
    assert head in text.split("\n") and line in text.split("\n"), (step.text, text)
    return None


def _held(step, name):
    return _kept_line(_world(step), name)[1] in _item_text(step).split("\n")
