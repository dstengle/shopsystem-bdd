"""Handlers of features/specification-reading.feature (i1866), each taking only a step of a scenario of the
specification-reading capability (`mine`): a capability read with a search phrase. The Givens are noted and written when
the When runs: the capability's file, holding each requirement the Givens say it has between two neighbours, the one before
matched by the search phrase and the one after not. A Then looks for the requirement in what was printed."""
import re
import sys

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
THING = re.compile(r"\bthe (capability|requirement|search phrase) ([a-z]+\d+)\b")
PHRASE = "writer keeping"


def mine(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "specification-reading"


def world(step):
    return step.context.setdefault("reading", {"held": [], "unmatched": set()})


def given(step):
    """`the capability c1 has the requirement r1`; `the search phrase s1 matches the requirement r1`, and it denied."""
    if not mine(step):
        return False
    names = [name for _, name in THING.findall(step.text)]
    if " does not match " in step.text:
        world(step)["unmatched"].add(names[1])
    elif " has the requirement " in step.text:
        world(step)["held"].append(names[1])
    return None


def requirement(w, name):
    said = "opens a page" if name in w["unmatched"] else "keeps the notes of a day"
    return "### [%s] What is %s\nWhen the writer %s, the notes service shall complete the request.\n" % (name, name, said)


def written(w, name):
    """The text of the file of the capability `name`."""
    return ("---\nid: capability/ex.com/prod/ctx/%s\nkind: capability\nlanguage: codified-2\n---\n\n# %s\n\n"
            "## Purpose\nWhat %s is for.\n\n## Behaviour\n### [r8] Before\nWhen the writer keeps the notes, the notes "
            "service shall keep the notes.\n\n%s\n### [r9] After\nWhen the reader leaves, the notes service shall complete "
            "the request.\n" % (name, name, name, "\n".join(requirement(w, held) for held in w["held"])))


def keep(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def reads(step):
    """The files the Givens say, then `spec read capability` of the one the When names, with its search phrase."""
    if not mine(step):
        return False
    lay, asked = layout.located(step.repo), dict(THING.findall(step.text))
    assert set(asked) == {"capability", "search phrase"}, step.text
    keep(lay.index, "---\nid: bounded-context/ex.com/prod/ctx\nkind: bounded-context\n---\n\n# Ctx\n\n## Purpose\nNotes.\n")
    keep(lay.capability(asked["capability"]), written(world(step), asked["capability"]))
    step.context["result"] = step.run("spec", "read", "capability", asked["capability"], "--words", PHRASE)
    return None


def printed(step):
    """What was printed, holding the neighbour the search phrase matches and neither the other nor a heading."""
    done = step.context["result"]
    assert done.outcome == "returned", (done.stdout, done.stderr)
    assert "### [r8]" in done.stdout, done.stdout
    assert "### [r9]" not in done.stdout and "## Behaviour" not in done.stdout, done.stdout
    return done.stdout


def returned(step):
    """The requirement printed as it is written."""
    if not mine(step):
        return False
    want = requirement(world(step), THING.findall(step.text)[-1][1])
    assert want in printed(step), (want, step.context["result"].stdout)
    return None


def left_out(step):
    """The requirement not printed, by its name."""
    if not mine(step):
        return False
    said = printed(step)
    assert not re.search(r"\b%s\b" % THING.findall(step.text)[-1][1], said), said
    return None


for _template in ("GivenK", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
W.local("WhenRuns")(reads)
W.local("ThenPrints")(returned)
W.local("ThenPrintsNot")(left_out)
