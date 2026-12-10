"""design-model-check's worlds of a response that makes a request with its parameters (b543, `response-request`), rows
design_model_check_worlds' TABLE takes first: the construct catalogue's request context
(grammar/corpus/constructs/request/: the decisions core and the registry port beside it), r1 a line whose response
asks the registry to publish the design-decision with a summary, which parsing's scenarios parse (and read in the
logical form) and consistency's translate with `spec logic`; and r1 a trigger on the registry's reply to the request
to publish the design-decision (b626, `reply-trigger`), or to publish every design-decision, a plural object no
reading gives a request (b726), and on its failure of that request (b727, `reply-failure`); and two lines on one
trigger whose responses ask the registry to lodge the design-decision on a shelf with its keeper (`oblique-role`, a
thing parameter), the second with a summary too, which `spec explain` of the second reads the first's request in
(b742), and of lodge's two frames of two prepositions the one the line used (b751), or the one preposition its two
frames share when neither takes the kinds of the request (b756: the registry, an actor, on <agent>); and r1 a line whose
response asks the registry to publish the design-decision with no parameter (i1230, `BARE`)."""
import importlib.util
import sys
from pathlib import Path

from plumbing import layout


def _sibling(name, module):
    if module not in sys.modules:
        spec = importlib.util.spec_from_file_location(module, Path(__file__).with_name(name))
        sys.modules[module] = loaded = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(loaded)
    return sys.modules[module]


H = _sibling("design_model_check_handlers.py", "shop_design_model_check_handlers")
VALUE = _sibling("design_model_check_worlds_value.py", "shop_design_model_check_worlds_value")
REQUESTING = ("When the person enters a design-decision, the decisions service shall publish the design-decision "
              "with the summary `s1`.")
REPLYING = ("When the registry completes the request to publish a design-decision, the decisions service shall keep "
            "the design-decision.")
FAILING = ("When the registry fails the request to publish a design-decision, the decisions service shall keep the "
           "design-decision.")
RESULTING = ("When the decisions service completes the request to enter a design-decision and returns a "
             "design-decision whose tier is `check`, the decisions service shall keep the design-decision.")
UNYIELDED = ("When the registry completes the request to publish a design-decision and returns a design-decision, the "
             "decisions service shall keep the design-decision.")
# reply-reason (i1229): a refusal's reply trigger on one reason of the operation; on a reason it has not, refused
REASONED = ("If the registry refuses the request to publish a design-decision with the `summary taken` reason, then "
            "the decisions service shall keep the design-decision.")
UNREASONED = REASONED.replace("summary taken", "title taken")
FORBIDDEN = REASONED.replace("shall keep", "shall not keep")
# a reason of another operation of the registry than the replied publish (r51, i1236)
WITHDRAW = "  operation withdraw(design-decision)  outcomes: done | refused: title taken\n"
CLOSED = "registry closed"     # a second reason of the registry's publish, for two lines on two reasons (r57)


def clashing(step):
    """The request context with r1 and r2 on one refusal reason of the registry's publish, r1 obliging keeping the
    design-decision and r2 forbidding it (consistency r56, i1229)."""
    VALUE.line(REASONED, FORBIDDEN)(step)


def apart(step):
    """The request context whose registry's publish has a second refusal reason, r1 on the first obliging keeping the
    design-decision and r2 on the second forbidding it (consistency r57, i1229)."""
    VALUE.line(REASONED, FORBIDDEN.replace("summary taken", CLOSED))(step)
    port = next(p for p in layout.located(step.repo).spec.rglob("registry.md") if "refused: " in p.read_text())
    port.write_text(port.read_text().replace("refused: summary taken", "refused: summary taken, " + CLOSED))
# response-request without parameters (i1230): the verb that names the operation alone, a request of it all the same
BARE = "When the person enters a design-decision, the decisions service shall publish the design-decision."
PLURAL = ("When the registry completes the request to publish every design-decision, the decisions service shall keep "
          "a design-decision.")
# fan-out-request (i1231): a response's request of every K, its parameter the K's own value; of a count, refused
FANNING = ("When the person enters a design-decision, the decisions service shall enter every design-decision that the "
           "design-decision supersedes with the tier of the design-decision.")
# rc-whose-and (i1344): the fan-out's things picked out by two "whose" clauses, of design-decision's tier and of a
# second attribute, standing, the world adds to the request context
WHOSING = ("When the person enters a design-decision, the decisions service shall enter every design-decision whose tier "
           "is `check` and whose standing is `open` with the tier of the design-decision.")
COUNTING = ("When the person enters a design-decision, the decisions service shall publish at least two "
            "design-decisions with the summary `s1`.")
LODGING = ("While a shelf has a keeper, when the person enters a design-decision, the decisions service shall lodge the "
           "design-decision on the shelf with the keeper")
SHELF = "\nobject shelf\n  relations: has → keeper (one)\n\nobject keeper\n"
SHELVED = ("\n- **shelf** (noun) → object shelf. Plural: shelves.\n"
           "- **keeper** (noun) → object keeper. Plural: keepers.\n")
LODGE = "  operation lodge(design-decision, shelf, keeper, summary)  outcomes: done\n"
LODGED = ("\n- **lodge** (verb, action) → operation registry.lodge. Forms: lodges, lodged. Frame: <actor> lodges "
          "<design-decision> on <shelf>.\n")
# lodge's first frame of another preposition before b742's (b751): explain says the one the line used, "on"
FRAMED = LODGED.replace("Frame: ", "Frame: <actor> lodges <design-decision> with <keeper>. Frame: ")
# lodge's two frames of one preposition before an agent, the registry in its place, whose kind no frame reads (b756)
SHARED = LODGED.replace("<design-decision> on <shelf>.", "<design-decision> on <agent>. Frame: <actor> lodges <keeper> "
                        "on <agent>.")


def lodging(step, lodged=LODGED, on="the shelf"):
    """The request context with a shelf, its keeper and the registry's lodge (b742): thing's r1 lodges the
    design-decision on the shelf (or `on`) with the keeper, r2 with the summary `s1` too; r2 the requirement
    explained."""
    text = LODGING.replace("on the shelf", "on " + on)
    VALUE.line(text + ".", text + " and the summary `s1`.")(step)
    spec = step.repo / "spec"
    for path, end, more in (("modules/decisions.md", "\nactor the person", SHELF), ("modules/registry.md", "```\n", LODGE)):
        text = (spec / path).read_text()
        at = text.rindex(end)
        (spec / path).write_text(text[:at] + more + text[at:])
    for path, more in (("vocabulary/decisions.md", SHELVED), ("vocabulary/registry.md", lodged)):
        (spec / path).write_text((spec / path).read_text().rstrip("\n") + more)
    step.context.setdefault("ids", {})["r2"] = "thing#r2"
    H.says(step, "r1", "thing#r1")
    H.says(step, "c1", "shall lodge a design-decision on %s with a keeper (by" % on.replace("the shelf", "a shelf"))


def requesting(step, text=REQUESTING):
    """The request context with r1 the line; the capability the When names (`spec logic` on it) run as `thing`."""
    VALUE.line(text)(step)
    for name in step.names:
        step.context.setdefault("ids", {})[name] = "thing"


def unreasoned(step):
    """The request context with r1 a refusal's trigger on `title taken`, a reason the registry's publish, the replied
    operation, has no refusal of though its withdraw has (parsing r51, i1236): the reason is read of the replied
    operation's outcomes, not of every operation's."""
    requesting(step, UNREASONED)
    port = layout.located(step.repo).spec.rglob("registry.md")
    port = next(p for p in port if "refused: " in p.read_text())
    text = port.read_text()
    at = text.rindex("```\n")
    port.write_text(text[:at] + WITHDRAW + text[at:])


def replying(step):
    """The request context with r1 a trigger on the registry's reply to the request to publish (b626)."""
    requesting(step, REPLYING)


def failing(step):
    """The request context with r1 a trigger on the registry's failure of the request to publish (b727), written here,
    not read off the catalogue."""
    requesting(step, FAILING)


def plural(step):
    """The request context with r1 a trigger on the reply to a request of a plural object (b726)."""
    requesting(step, PLURAL)


def fanning(step):
    """The request context with r1 a response's request of every design-decision the entered one supersedes, each
    with its own tier (fan-out-request, i1231)."""
    requesting(step, FANNING)


def whosing(step):
    """The request context whose design-decision has a standing too, `open` or `closed`, with r1 a response's request
    of every design-decision whose tier is `check` and whose standing is `open` (rc-whose-and, i1344)."""
    import spec_modules
    requesting(step, WHOSING)
    model = next(p for p in spec_modules.files(step.repo) if p.stem == "decisions")
    words = layout.located(step.repo).vocabulary / model.name
    for path, old, new in ((model, "judgement\n", "judgement; standing: open | closed\n"),
                           (words, "\n- **title**",
                            "\n- **standing** (attribute) → attribute design-decision.standing.\n- **title**")):
        text = path.read_text()
        assert old in text, (path, old)
        path.write_text(text.replace(old, new, 1))


def counting(step):
    """The request context with r1 a response's request of at least two design-decisions, a count (i1231)."""
    requesting(step, COUNTING)


# the consequence c1 the Then expects, by the prepositions the scenario's Givens bring in (b783): of two, lodge's
# frame the line's kinds pick, "on" a shelf (g46); of one its two frames share, "on" the registry (g47)
SAID = {2: "shall lodge a design-decision on a shelf with a keeper (by",
        1: "shall lodge a design-decision on the registry with a keeper (by"}


def shared(step):
    """True in consistency's g47, whose frames share their preposition (b756): the world `framed` builds, by group."""
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "consistency" and "g47" in found.tags


def framed(step):
    """lodging's world with lodge's two frames of two prepositions, "with" <keeper> first (b751); of one preposition,
    "on" <agent>, in consistency's g47, whose frames share their preposition (b756), picked by its group (b761); the
    consequence c1 said as the scenario's own prepositions say it, not as the world built (b783)."""
    if shared(step):
        lodging(step, SHARED, "the registry")
    else:
        lodging(step, FRAMED)
    prepositions = len(step.context.get("kinds", {}).get("preposition", []))
    assert prepositions in SAID, (step.request.node.nodeid, "prepositions", prepositions)
    H.says(step, "c1", SAID[prepositions])


ROWS = [
    (("requirement use `reply-reason`", "requirement has trigger", "requirement oblige act", "requirement forbid act"),
     clashing, {}),
    (("requirement use `reply-reason`", "requirement has replied reason", "requirement oblige act",
      "requirement forbid act"), apart, {}),
    (("requirement use `reply-reason`", "requirement has replied reason"), unreasoned,
     {"r2": 'the replied reason "`title taken`"'},
     ("no operation outcome of a replied operation of the requirement has replied reason",)),
    (("requirement use `reply-reason`",), lambda step: requesting(step, REASONED), {}),
    (("requirement use `reply-result`", "requirement has reply result"), lambda step: requesting(step, UNYIELDED),
     {"r2": 'the reply result "a design-decision"'}, ("requirement use operation",)),
    (("requirement use `reply-result`",), lambda step: requesting(step, RESULTING), {}),
    (("requirement has trigger", "requirement has consequence", "requirement use `response-request`",
      "requirement use `oblique-role`", "term has frame", "frame has preposition"), framed, {}),
    (("requirement has trigger", "requirement has consequence", "requirement use `response-request`",
      "requirement use `oblique-role`"), lodging, {}),
    (("requirement use `reply-failure`",), failing, {}),
    (("requirement use `rc-whose-and`",), whosing, {},
     ("requirement use `fan-out-request`", "capability has requirement", "requirement has translation")),
    (("requirement use `fan-out-request`",), fanning, {}),
    (("requirement use `response-request`", "requirement use `count`", "requirement has plural object"), counting, {}),
    (("requirement use `reply-trigger`", "requirement has plural object"), plural, {}),
    (("requirement use `reply-trigger`",), replying, {}, ("capability has requirement", "requirement has translation")),
    (("requirement use `response-request`", "requirement has response", "response has no parameter"),
     lambda step: requesting(step, BARE), {}),
    (("requirement use `response-request`",), requesting, {},
     ("capability has requirement", "requirement has translation")),
]
