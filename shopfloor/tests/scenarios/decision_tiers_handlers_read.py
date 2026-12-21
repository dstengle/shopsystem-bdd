"""decisions' `shop spec list decisions` and `shop spec read decision` (i1782: r34, r36-r38), `local`s of
work_queue_world's table for these scenarios alone (`mine`): the Givens of a design-decision's id, summary and number
and of one that does not exist, the two Whens, and the Thens of the whole text read and of every decision listed.
Beside the scenario's own decisions, a listing's world holds a superseded judgement decision and an accepted one of
another tier, which the listing leaves out. Also r9's Then that the summary a refusal names is the design-decision's,
which the lay of these lines wrote."""
import re
import sys

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
H = sys.modules["shop_design_model_check_handlers"]
LIST, READ = "`spec list decisions", "`spec read decision"


def tiers():
    """decision_tiers_handlers.py, asked for when a step runs and never at import: an audit of a context folder
    elsewhere imports this file too, and would find the running plugin's handlers beside the folder's own."""
    return sys.modules["shop_decision_tiers_handlers_foundation"].tiers()


def mine(step):
    return any("lists the judgement decisions" in text or " reads the design-decision " in text
               for text in W.scenario_texts(step))


def ident(name):
    return "design-decision/%s/%s" % (tiers().PATH, name)


def file_of(step, name):
    return layout.located(step.repo).decisions / ("%s.md" % name)


@W.local("GivenK", "id")
def given_id(step):
    """`an id i1`: the design-decision that has it gives it."""
    return None if mine(step) else False


@W.local("GivenK", "summary")
def given_summary(step):
    """`a summary s2`: the design-decision that has it gives it."""
    return None if mine(step) else False


@W.local("GivenDoes")
def has(step):
    """`the design-decision d1 has the id i1` (the summary s2): the id its file gives, the summary set in its file."""
    if step.term != "has" or not step.text.startswith("the design-decision ") or not mine(step):
        return False
    D = tiers()
    name, thing = (D.bare(n) for n in step.names[:2])
    if " has the id " in step.text:
        D.says(step, thing, ident(name))
    elif " has the summary " in step.text:
        said = "What %s decides, in one sentence." % name
        D.field(step, name, "summary", said)
        D.says(step, thing, said)
    else:
        return False
    return None


@W.local("GivenK_A", "design-decision")
def numbered(step):
    """`the decision number of the design-decision d1 is `2``: the number its file is named by when the When runs."""
    if step.attribute != "decision number":
        return False
    step.context.setdefault("values", {})[(step.names[0], step.attribute)] = step.values[0]
    return None


@W.local("GivenDoesNot")
def absent(step):
    """`the design-decision d1 does not exist`: no file gives its id."""
    if step.term != "exist" or not step.subject.startswith("the design-decision ") or not mine(step):
        return False
    file_of(step, tiers().bare(step.names[0])).unlink(missing_ok=True)
    return None


@W.local("WhenRuns")
def lists(step):
    """`spec list decisions`, each numbered decision's file named by its number first."""
    if not str(step.term).startswith(LIST):
        return False
    D = tiers()
    H.base(step.repo, step.context)
    D.decision(step, "replaced", tier="judgement", status="superseded")
    D.decision(step, "checked", tier="check")
    for (name, attribute), value in step.context.get("values", {}).items():
        if attribute == "decision number":
            file_of(step, name).rename(file_of(step, "%04d-%s" % (int(D.bare(value)), name)))
            D.says(step, name, ident(name))
    step.context["result"] = step.run("spec", "list", "decisions")
    step.context["listed"] = True
    return None


@W.local("WhenRuns")
def reads(step):
    """`spec read decision <d1's id>`."""
    if not str(step.term).startswith(READ):
        return False
    D = tiers()
    H.base(step.repo, step.context)
    name = next(D.bare(n) for n in step.names if n.startswith("d"))
    D.says(step, name, ident(name))
    step.context["result"] = step.run("spec", "read", "decision", ident(name))
    step.context["read"] = file_of(step, name)
    return None


@W.local("ThenPrints")
def printed(step):
    """A decision read is printed whole; of a listing, every judgement decision in force is printed and no other, in
    the order of the numbers the Givens gave."""
    if "read" in step.context:
        done = step.context["result"]
        assert done.stdout == step.context["read"].read_text(), (done.stdout, done.stderr)
        return None
    if step.context.get("listed") and getattr(step, "order", None) is not None:
        done = step.context["result"]
        numbers = {name: int(tiers().bare(value)) for (name, _), value in step.context["values"].items()}
        found = [line.split(": ", 1)[0] for line in done.stdout.splitlines()]
        want = [ident(n) for n in sorted(numbers, key=numbers.get, reverse=step.order[1] == "descending")]
        assert numbers and found == want, (want, done.stdout, done.stderr)
        return None
    return False


@W.local("ThenDoes")
def summary_named(step):
    """`the design-decision d1 has the summary s1` after a refusal that names s1 (r9): the summary is the one d1 was
    entered without, which the refusal names as the option that gives it."""
    if step.term != "has" or not re.fullmatch(r"the design-decision \S+ has the summary \S+", step.text):
        return False
    done = step.context["result"]
    assert "--summary" in done.stderr, (done.stdout, done.stderr)
    assert not list(layout.located(step.repo).decisions.glob("*-decided-once.md")), "a decision was written"
    return None
