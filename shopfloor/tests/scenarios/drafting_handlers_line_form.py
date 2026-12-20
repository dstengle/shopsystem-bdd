"""drafting's line form written into an item (drafting#r151-r154, i1744). Each a `local` handler that takes a step of
those scenarios (`mine`) and returns False on any other. The world is composition_handlers' context (its module
`tickets`, its line forms and the line its form gives) with a capability of that module; the item, written at the When,
holds for a reword a line of its own as `ticketing#r1`. The When runs `work line <item> --into ticketing <form>`
(r151, r153) or `--reword ticketing#r1 <form>` (r152, r154). The Thens read the item as committed: the requirement the
form composes, whose tree is the one `spec compose` gives the form, and nothing of the form; or the refusal, which
names the trigger object and exactly what it accepts, the item as it was."""
import json
import re
import sys

from plumbing import layout

W, B, R = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_readiness_world"))
local = W.local
TAGS = {"r151", "r152", "r153", "r154"}
REWORDS, REFUSED = {"r152", "r154"}, {"r153", "r154"}
CAPABILITY, RID = "ticketing", "r1"
OLD = "When the person shows a board, the epics service shall return the board."
OWN = "### %s\n\n#### [g1] Shown\n- [%s] %s" % (CAPABILITY, RID, OLD)
TEXT = ("---\nid: capability/example.org/fixture/%s\nkind: capability\ntitle: Ticketing\nnarrator: a person\n"
        "group: service\nmodule: %s\nspecifies: service epics\nlanguage: codified-2\nretired: []\nunbuilt: []\n---\n\n"
        "# Ticketing\n\n## Purpose\nA person sees the roadmap.\n\n## Behaviour\n\n### [g1] Shown\n")     # of groups (i1760)
# composition_handlers, which vocab.load_handlers loads before this file (by their names' order)
C = next(m for m in list(sys.modules.values())
         if str(getattr(m, "__file__", None)).endswith("composition_handlers.py"))


def _tag(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return next(iter(TAGS & set(found.tags)), None) if found is not None else None


def mine(step):
    """The id of drafting's scenario the step is of, r151 to r154; None of any other."""
    return _tag(step) if sys.modules["vocab"].origin(step.request.node) == "drafting" else None


def _form(step):
    return json.dumps(C.FORMS["g3" if mine(step) in REFUSED else "g1"])


@local("GivenK")
@local("GivenDoes")
@local("GivenDoesNot")
@local("GivenNo")
def given(step):
    """an item, a requirement it holds, a line form and its slots: what the When writes."""
    return None if mine(step) else False


@local("WhenRuns")
@local("WhenRequests")
def run(step):
    """`work line <item>` given the line form in the requirement line's place."""
    if not mine(step):
        return False
    C.build(step.repo)
    path = layout.located(step.repo).capability(CAPABILITY)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT % (CAPABILITY, C.MODULE))
    reword = mine(step) in REWORDS
    B.write_item(step, "i1", status="shaped", sections={"Requirements": OWN} if reword else {})
    where = ["--reword", "%s#%s" % (CAPABILITY, RID)] if reword else ["--into", CAPABILITY]
    step.context["line_form_before"] = (step.repo / step.context["items"]["i1"]).read_text()
    B.run_work(step, "line", B.ident("i1"), *where, _form(step), stdin=R.NO_INPUT["stdin"], timeout=300)
    return None


def _committed(step):
    """The item as committed by the run, which completed and left it clean."""
    done, rel = step.context["result"], step.context["items"]["i1"]
    assert done.gave("done"), (step.text, done.stdout, done.stderr)
    assert W.git(step.repo, "rev-parse", "HEAD").strip() != step.context["head"], step.text
    assert not W.git(step.repo, "status", "--porcelain").strip(), step.text
    return W.git(step.repo, "show", "HEAD:%s" % rel)


def _kept(step):
    """The one requirement the item holds, under its id, the reword's in place of the line it had."""
    held = re.findall(r"(?m)^- \[(r\d+)\] (.*)$", _committed(step))
    assert len(held) == 1 and held[0][0] == RID, held
    return held[0][1]


def _composed(step):
    """What `spec compose` gives of the form: the requirement and its tree."""
    made = step.context.get("line_form_composed")
    if made is None:
        done = step.run("spec", "compose", _form(step), "--json", timeout=300)
        made = step.context["line_form_composed"] = json.loads(done.stdout)["content"]
    return made


@local("ThenHas")
@local("ThenDoes")
@local("ThenK_A")
def kept(step):
    """the line form has the tree t1, the requirement the item holds has it too: `spec parse` of the line the item
    holds gives the tree `spec compose` gives the form; the drafting service keeps it and the item holds it: the line
    the form is to give, committed."""
    if mine(step) not in TAGS - REFUSED:
        return False
    if "line form" in step.text:
        assert _composed(step)["tree"], step.text
    elif "tree" in step.text:
        read = step.run("spec", "parse", _kept(step), timeout=300)
        assert read.gave("done") and read.stdout.strip() == _composed(step)["tree"], (read.stdout, read.stderr)
    else:
        assert _kept(step) == C.LINES["g1"], step.text
    return None


@local("ThenDoesNot")
def form_not_kept(step):
    """the drafting service does not keep the line form: no slot of it in any file the run committed."""
    if mine(step) not in TAGS - REFUSED:
        return False
    _committed(step)
    written = W.git(step.repo, "show", "--format=%B", "HEAD")
    assert not [slot for slot in C.FORM if slot in written] and "{" not in written, written
    return None


@local("ThenExitsErr")
@local("ThenDoes")
@local("ThenPrintsNot")
@local("ThenDoesNot")
def refused(step):
    """refuses the request, nothing changed; names the form slot and each element it accepts, and no other."""
    if mine(step) not in REFUSED:
        return False
    done = step.context["result"]
    assert done.gave("refused"), (done.stdout, done.stderr)
    assert W.git(step.repo, "rev-parse", "HEAD").strip() == step.context["head"], step.text
    assert (step.repo / step.context["items"]["i1"]).read_text() == step.context["line_form_before"], step.text
    name = step.names[-1] if step.names else ""
    said = done.stderr
    if "not name" in step.text:
        assert C.OTHER not in said, said
    elif name == "f1":
        assert "the form slot %s" % C.SLOT in said, said
    elif name in C.ACCEPTED:
        assert C.ACCEPTED[name] in said.split("it accepts:", 1)[1], said
    else:
        assert step.term in ("refuse", "refuses"), step.text
    return None
