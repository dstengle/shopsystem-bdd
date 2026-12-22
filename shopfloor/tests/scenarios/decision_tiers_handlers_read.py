"""decisions' `shop spec list decisions` and `shop spec read decision` (i1782, i1860: r34, r37, r38,
r42-r45), `local`s of work_queue_world's table for these scenarios alone (`mine`): the Givens of a design-decision's
short name, summary and number, of one that does not exist and of a short name that identifies one or none, the two
Whens, and the Thens of the whole text read, of every decision listed and of the length of the list, which is
shopfloor's own: its decisions are the world of that scenario.
Beside the scenario's own decisions, a listing's world holds a superseded judgement decision and an accepted one of
another tier, which the listing leaves out. Also r9's Then that the summary a refusal names is the design-decision's,
which the lay of these lines wrote."""
import re
import shutil
import sys

from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
H = sys.modules["shop_design_model_check_handlers"]
LIST, READ = "`spec list decisions", "`spec read decision"
ANSWER_LIMIT = 30000      # the vocabulary's answer limit: the characters of an answer an agent is shown whole


def tiers():
    """decision_tiers_handlers.py, asked for when a step runs and never at import: an audit of a context folder
    elsewhere imports this file too, and would find the running plugin's handlers beside the folder's own."""
    return sys.modules["shop_decision_tiers_handlers_foundation"].tiers()


def mine(step):
    return any("lists the judgement decisions" in text or " reads the design-decision " in text
               or " reads the short name " in text
               for text in W.scenario_texts(step))


def ident(name):
    return "design-decision/%s/%s" % (tiers().PATH, name)


def file_of(step, name):
    return layout.located(step.repo).decisions / ("%s.md" % name)


@W.local("GivenK", "short name")
def given_short_name(step):
    """`a short name s2`: the design-decision that has it, or the step of what it identifies, gives it."""
    return None if mine(step) else False


@W.local("GivenK", "summary")
def given_summary(step):
    """`a summary s2`: the design-decision that has it gives it."""
    return None if mine(step) else False


@W.local("GivenDoes")
def has(step):
    """`the design-decision d1 has the short name s2` (the summary s3): the last part of the id its file gives, the
    summary set in its file."""
    if step.term != "has" or not step.text.startswith("the design-decision ") or not mine(step):
        return False
    D = tiers()
    name, thing = (D.bare(n) for n in step.names[:2])
    if " has the short name " in step.text:
        D.says(step, thing, name)
    elif " has the summary " in step.text:
        said = "What %s decides, in one sentence." % name
        D.field(step, name, "summary", said)
        D.says(step, thing, said)
    else:
        return False
    return None


@W.local("GivenDoes")
def identifies(step):
    """`the short name s2 identifies the design-decision d1` (`no design-decision`): the last part of d1's id, or a
    name that is the last part of none."""
    if not step.text.startswith("the short name ") or " identifies " not in step.text or not mine(step):
        return False
    D = tiers()
    names = [D.bare(n) for n in step.names]
    D.says(step, names[0], names[1] if len(names) > 1 else "decided-nowhere")
    return None


W.local("GivenDoesNot")(identifies)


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
    """`spec list decisions`, each numbered decision's file named by its number first; for the scenario of the list's
    length, on shopfloor's own decisions."""
    if not str(step.term).startswith(LIST):
        return False
    D = tiers()
    H.base(step.repo, step.context)
    D.decision(step, "replaced", tier="judgement", status="superseded")
    D.decision(step, "checked", tier="check")
    for (name, attribute), value in step.context.get("values", {}).items():
        if attribute == "decision number":
            file_of(step, name).rename(file_of(step, "%04d-%s" % (int(D.bare(value)), name)))
            D.says(step, name, name)
    if any("the judgement list " in text for text in W.scenario_texts(step)):
        shutil.copytree(layout.located(plugin_home.PLACE).decisions, layout.located(step.repo).decisions,
                        dirs_exist_ok=True)
    step.context["result"] = step.run("spec", "list", "decisions")
    step.context["listed"] = True
    return None


@W.local("WhenRuns")
def reads(step):
    """`spec read decision <d1's id>`, or the short name the step names, beside a decision whose short name only
    starts with it."""
    if not str(step.term).startswith(READ):
        return False
    D = tiers()
    H.base(step.repo, step.context)
    if any(" reads the short name " in text for text in W.scenario_texts(step)):
        name = step.context["says"][D.bare(step.names[-1])]
        D.decision(step, name + "-elsewhere", tier="judgement")
        kept = file_of(step, "0007-" + name)     # named by its number, so its file's name is not the short name
        if file_of(step, name).is_file():
            file_of(step, name).rename(kept)
        step.context["result"] = step.run("spec", "read", "decision", name)
        step.context["read"] = kept
        return None
    name = next(D.bare(n) for n in step.names if n.startswith("d"))
    D.says(step, name, ident(name))
    step.context["result"] = step.run("spec", "read", "decision", ident(name))
    step.context["read"] = file_of(step, name)
    return None


@W.local("ThenPrints")
def printed(step):
    """A decision read is printed whole; of a listing, every judgement decision in force is printed and no other, in
    the order of the numbers the Givens gave. A short name listed opens its line, and the list is not empty."""
    if "read" in step.context:
        done = step.context["result"]
        assert done.stdout == step.context["read"].read_text(), (done.stdout, done.stderr)
        return None
    if step.context.get("listed") and " the short name " in step.text:
        done = step.context["result"]
        short = step.context["says"][tiers().bare(step.names[-1])]
        assert [line.split(": ", 1)[0] for line in done.stdout.splitlines()] == [short], (done.stdout, done.stderr)
        return None
    if step.context.get("listed") and " the judgement list " in step.text:
        done = step.context["result"]
        assert done.returncode == 0 and done.stdout.strip(), (done.stdout, done.stderr)
        return None
    if step.context.get("listed") and getattr(step, "order", None) is not None:
        done = step.context["result"]
        numbers = {name: int(tiers().bare(value)) for (name, _), value in step.context["values"].items()}
        found = [line.split(": ", 1)[0] for line in done.stdout.splitlines()]
        want = sorted(numbers, key=numbers.get, reverse=step.order[1] == "descending")
        assert numbers and found == want, (want, done.stdout, done.stderr)
        return None
    return False


@W.local("ThenDoesNot")
def within_the_limit(step):
    """`the judgement list j1 does not exceed the answer limit`: the whole answer has fewer characters than it."""
    if not step.text.startswith("the judgement list ") or step.term != "exceed":
        return False
    printed_whole = step.context["result"].stdout
    assert len(printed_whole) < ANSWER_LIMIT, "%d characters" % len(printed_whole)
    return None


def untaken(step):
    raise AssertionError("no decision scenario takes the step: %s" % step.text)


sys.modules["vocab"].handler("ThenDoesNot", "exceed")(untaken)     # the key `features vocab --check` reads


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
