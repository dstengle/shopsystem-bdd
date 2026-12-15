"""Handlers of the mention lists' scenarios of features/pages.feature (i1582): the shop of pages_testing with three
quotes and two design-decisions more, which the notes of the item `i1` name as a range and as a list (NOTE), and
`work open <artifact name> --json` run for what a scenario opens: each artifact the lists name, for its link back to
`i1`; the requirement `kitchen#r2` `i1` holds, for its links and its titles under Why it is here; or the item that holds
the lists, `i1`, for its links. What is opened is what the scenario's artifact name identifies."""
import json
import sys

import pages_testing as P
from plumbing import layout

W = sys.modules["shop_work_queue_world"]
local = W.local

QUOTES = {"quote-11": "pans hang by the stove", "quote-12": "lids hang beside them", "quote-13": "nothing is stacked"}
DECISIONS = {"design-decision/pans-are-hung": "0011. Pans are hung", "design-decision/lids-are-hung": "0012. Lids are hung"}
NOTE = "The person said so in quotes 11 to 13, and it stands on decisions 0011 and 0012."


def scenario(step):
    return " / ".join(W.scenario_texts(step))


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and "a mention list m1" in scenario(step))


def listed(step):
    """{the artifact name a scenario's list names: its title} of the kind the scenario is of."""
    return DECISIONS if " a design-decision " in scenario(step) else QUOTES


def write(root):
    P.write(root)
    lay = layout.located(root)
    for name, words in QUOTES.items():
        P._file(lay.quotes / ("%s.md" % name.split("-")[1]), "quote", name,
                (("session", "s1"), ("message", "m1"), ("date", "2026-12-12")), "# %s\n\n> %s\n" % (name, words))
    for name, title in DECISIONS.items():
        slug = name.split("/")[1]
        P._file(lay.decisions / ("%s-%s.md" % (title[:4], slug)), "design-decision", slug,
                (("summary", '"%s"' % title[6:]), ("status", "accepted"), ("tier", "judgement")),
                "# %s\n\n## Decision\n\nSo.\n" % title)
    item = lay.backlog / "i1.md"
    item.write_text(item.read_text().replace("It squeaked on Tuesday.", "It squeaked on Tuesday. " + NOTE))


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    write(step.repo)
    W.init(step.repo)
    said = scenario(step)
    opened = {"the artifact name a2 identifies the requirement r1": ["kitchen#r2"],
              "the artifact name a2 identifies the item i1": ["i1"]}
    names = ([*QUOTES, "decision 0012"] if " does not identify " in said else
             next((names for given, names in opened.items() if given in said), None))
    assert names, ("no artifact the scenario opens is in its fixture", said)
    step.context["listed"] = [(name, step.run("work", "open", name, "--json")) for name in names]
    return None


def pages(step):
    out = []
    for name, done in step.context["listed"]:
        assert done.gave("returned"), (step.text, name, done.stderr)
        out.append((name, json.loads(done.stdout)["content"]))
    return out


@local("ThenPrints")
def then_returns(step):
    """The page has a link, or a link back, or the title of each artifact the list names under Why it is here."""
    if not mine(step):
        return False
    for name, page in pages(step):
        if " the artifact title " in step.text:
            cites = {c["name"]: c["title"] for c in page["cites"] if c["name"] in listed(step)}
            assert cites == listed(step), (step.text, name, page["cites"])
        else:
            assert page["links_back" if " the link back " in step.text else "links"], (step.text, name)
    return None


@local("ThenDoes")
def then_does(step):
    """The link back is for the item that holds the list; the links are for each artifact the list names."""
    if not mine(step):
        return False
    for name, page in pages(step):
        if step.text.startswith("the link back "):
            assert step.text.endswith(" is for the item i1"), (step.text, "the list's holder is the item i1")
            assert "i1" in [link["for"] for link in page["links_back"]], (step.text, name, page["links_back"])
        else:
            opens = [link["opens"] for link in page["links"]]
            assert all(one in opens for one in listed(step)), (step.text, name, page["links"])
    return None
