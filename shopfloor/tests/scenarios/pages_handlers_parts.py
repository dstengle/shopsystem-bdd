"""Handlers of features/pages.feature on an answer given in parts and on the artifact listings (i1865, r124-r129): the shop
of pages_parts_testing written, and `work show` run for a text of each kind that does not fit in the answer limit, or
`work listing` for each artifact listing. With a text part that has a next part, every such part of each is asked for,
the last one too, so that the Thens see that it alone has no part notice. A Then is checked on every answer."""
import sys

import pages_parts_testing as P

W = sys.modules["shop_work_queue_world"]
local = W.local
ASKING = ("the person shows the words of the text ", "the person reads the artifact listing ")


def scenario(step):
    return " / ".join(W.scenario_texts(step))


def asking(step):
    said = scenario(step)
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages" and any(
        words in said for words in ASKING)


def run(step, *words):
    """The answer to `work <words>`."""
    done = step.run("work", *words)
    assert done.gave("returned") or done.gave("done"), (step.text, words, done.stderr)
    return done.stdout


@local("WhenRuns")
def when_asked(step):
    if not asking(step):
        return False
    P.write(step.repo)
    W.init(step.repo)
    said = scenario(step)       # as the feature words it: `step.text` words the command
    if " with the search phrase " in said:
        step.context["searched"] = [(listing, given, left, run(step, "listing", listing, "--search", phrase))
                                    for listing, phrases in P.SEARCHES.items()
                                    for phrase, (given, left) in phrases.items()]
        return None
    commands = [("listing", name) for name in P.LISTINGS] if "artifact listing" in said else [
        ("show", name) for name in (*P.LONG, *P.VIEWED)]
    step.context["first"] = {command: run(step, *command) for command in commands}
    step.context["parts"] = {}
    if " with the text part " in said:
        for command, first in step.context["first"].items():
            many = P.parted(first)[2]
            assert many and many > 1, (step.text, command, first[-200:])
            step.context["parts"][command] = [run(step, *command, "--part", str(n)) for n in range(1, many + 1)]
    return None


def whole(step, command):
    """What the parts of the answer to `command` are to make: the file of a text, or None where a view of it is shown."""
    at = P.LONG.get(command[1])
    return at(P.layout.default(step.repo)).read_text() if command[0] == "show" and at else None


@local("ThenPrints")
def then_returns(step):
    """The first part, with which the whole begins, no longer than the answer limit; the part notice of an answer; the
    listing entries the search phrase matches, and no other."""
    if not asking(step):
        return False
    if " the listing entry " in step.text:
        for listing, given, _, answer in step.context["searched"]:
            assert P.names(answer) == given, (step.text, listing, answer[:400])
        return None
    assert step.context["first"], step.text
    for command, answer in step.context["first"].items():
        part, following, _ = P.parted(answer)
        assert part and len(answer) <= P.LIMIT, (step.text, command, len(answer))
        if " the first part " in step.text:
            text = whole(step, command)
            assert text is None or text.startswith(part), (step.text, command, part[-200:])
        else:
            assert " the part notice " in step.text, step.text
            assert following == 2, (step.text, command, answer[-200:])
    return None


@local("ThenDoes")
def then_does(step):
    """The first part has a next part, and the part notice is for it: of each part asked for, for the one after it, none
    of the last, and the parts one after another make the whole."""
    if not asking(step):
        return False
    for command, answer in step.context["first"].items():
        _, following, many = P.parted(answer)
        assert following == 2 and many >= 2, (step.text, command, answer[-200:])
        assert P.NOTICE.search(answer)[3] == "shop work %s %s --part 2" % command, (step.text, answer[-200:])
    for command, answers in step.context["parts"].items():
        read = [P.parted(answer) for answer in answers]
        assert [following for _, following, _ in read] == [*range(2, len(read) + 1), None], (step.text, command)
        text = whole(step, command)
        assert text is None or "".join(part for part, _, _ in read) == text, (step.text, command)
        assert command[0] == "show" or sum(len(P.names(a)) for a in answers) == P.LISTINGS[command[1]], step.text
    return None


@local("ThenPrintsNot")
def then_leaves_out(step):
    """The listing leaves out each artifact the search phrase does not match, and gives the one it does."""
    if not asking(step):
        return False
    for listing, given, left, answer in step.context["searched"]:
        found = P.names(answer)
        assert found == given and not set(left) & set(found), (step.text, listing, answer[:400])
    return None
