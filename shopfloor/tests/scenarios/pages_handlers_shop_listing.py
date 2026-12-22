"""Handlers of features/pages.feature on a search of the whole shop (i1867, r131-r133): the shop of
pages_shop_listing_testing written and `work listing shop --search` run for its search phrase, or where a Given says the
phrase matches no text for each of pages_testing's UNMATCHED. An artifact a scenario names stands for each one found."""
import sys

import pages_shop_listing_testing as P

W = sys.modules["shop_work_queue_world"]
local = W.local
CLOSENESS = ("whole name", "whole title", "name and title", "words")      # as the vocabulary orders it


def searching(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages" and any(
        "the person reads the shop listing" in said for said in W.scenario_texts(step))


@local("WhenRuns")
def when_searched(step):
    if not searching(step):
        return False
    P.write(step.repo)
    W.init(step.repo)
    none = any("matches no text" in said for said in W.scenario_texts(step))
    step.context["listed"] = {}
    for phrase in P.P.UNMATCHED if none else [P.PHRASE]:
        done = step.run("work", "listing", "shop", "--search", phrase)
        assert done.gave("returned"), (step.text, phrase, done.stderr)
        step.context["listed"][phrase] = done.stdout
    return None


def column(step, at):
    return [line[at] for line in P.read(step.context["listed"][P.PHRASE])]


@local("ThenPrints")
def then_returns(step):
    """`no matches` alone; the entries, in order of closeness; the kind, the title or the passage of each found."""
    if not searching(step):
        return False
    if "`no matches`" in step.text:
        assert set(step.context["listed"].values()) == {"no matches\n"}, (step.text, step.context["listed"])
    elif "ordered by closeness, in ascending order" in step.text:
        near = {found.name: CLOSENESS.index(found.closeness) for found in P.FOUND}
        given = [near[name] for name in column(step, 0)]
        assert given == sorted(given) and set(given) == set(range(len(CLOSENESS))), (step.text, column(step, 0))
    elif " the listing entry " in step.text:
        assert sorted(column(step, 0)) == sorted(found.name for found in P.FOUND), (step.text, column(step, 0))
    else:
        (at, field), = [(at, field) for at, field, said in ((1, "kind", " the artifact kind "),
                                                            (2, "title", " the artifact title "),
                                                            (3, "passage", " the matched passage ")) if said in step.text]
        assert dict(zip(column(step, 0), column(step, at))) == {
            found.name: getattr(found, field) for found in P.FOUND}, (step.text, column(step, at))
    return None


@local("ThenPrintsNot")
def then_leaves_out(step):
    """No words of an artifact found but those around the first place of the word."""
    if not searching(step):
        return False
    assert " the matched passage " in step.text, step.text
    assert not [said for said in P.LEFT if said in step.context["listed"][P.PHRASE]], step.text
    return None


@local("ThenDoes")
def then_does(step):
    """Each listing entry is for the artifact it names: `work show` takes the name and shows that artifact."""
    if not searching(step):
        return False
    assert " is for the text " in step.text, step.text
    for name in column(step, 0):
        assert step.run("work", "show", name).gave("returned"), (step.text, name)
    return None
