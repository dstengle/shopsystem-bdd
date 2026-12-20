"""scenarios' capability with a requirement no requirement group has (r61, r60, i1759, i1542), written at the When: its
requirement r1 stands under its own heading `### [r1] <title>`, its line the paragraph below it, wrapped, then its
`serves:` line and its given block; of r60, the capability has a requirement of a group beside it; of r61, its feature
holds the scenario of a group tag (`OLD`), as it was generated while a group had the requirement. The Thens read the
whole scenario the feature holds of r1, by its title and by its one tag, and that no scenario of a group tag is left,
or the refusal, its reason and that no feature was written."""
import re

from plumbing import layout

KIND = "group tag"
TITLE, TAG = "A shelf is kept as a client gave it", "r1"
OLD = "A shelf of a group"
GIVEN = ["the file `a.txt` holds:", "  one line"]
DATA = '    Given the file `a.txt` holds:\n      """\n      one line\n      """\n'
GROUP = "### [g2] %s\n- [r2] %s\n"
NONE = ("no", "requirement group")


def mine(w):
    return any(verb == "has" and a == NONE and w["kinds"].get(b) == "requirement" for verb, a, b, _ in w["facts"])


def wrapped(line):
    """The line over two lines of text, as a paragraph of a capability file is wrapped."""
    words = line.split(" ")
    return " ".join(words[:3]) + "\n" + " ".join(words[3:])


def prepare(step, w, capability, examples, name, kind):
    """The capability written by `capability`, of the catalogue's `examples`; the name the command runs on."""
    (_, line), (code, other) = examples[:2]
    text = "### [%s] %s\n%s\nserves: keep-a-shelf\n\n```given\n%s\n```\n" % (TAG, TITLE, wrapped(line), "\n".join(GIVEN))
    w["mixed"] = any(verb == "has" and kind(w, a) == "requirement group" for verb, a, *_ in w["facts"])
    capability(step.repo, text + ("\n" + GROUP % (code, other) if w["mixed"] else ""))
    for c in [n for n, k in w["kinds"].items() if k == "capability"]:
        w["values"][c] = name
    if any(verb == "has" and kind(w, b) == KIND for verb, _, b, _ in w["facts"]):
        path = layout.located(step.repo).feature(name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("Feature: %s\n\n  @g1 @%s\n  Scenario: %s\n    Given a shelf s1\n" % (name, TAG, OLD))
    return [name]


def then(step, w, name):
    done, path = step.context["result"], layout.located(step.repo).feature(name)
    if w["mixed"]:
        return refused(step, done, path, name)
    assert done.returncode == 0, done.stdout + done.stderr
    text = path.read_text()
    tags, title, first = text.split("\n\n", 1)[1].split("\n", 2)
    if step.term == "has" and step.nps[-1].startswith("the requirement title"):     # the requirement's, the scenario's
        assert title == "  Scenario: " + TITLE, text
    elif step.term == "has":
        assert step.nps[-1].startswith("the requirement tag") and tags == "  @" + TAG, text
    else:       # keeps the scenario, its example data first, then its steps; keeps the requirement tag
        assert text.count("Scenario: ") == 1 and first.startswith(DATA) and "    When " in first, text


def then_not(step, w, name):
    """`does not keep the scenario s2`, the one of a group tag: gone from the feature, and no tag of a group in it."""
    done, text = step.context["result"], layout.located(step.repo).feature(name).read_text()
    assert done.returncode == 0 and w["kinds"].get(step.names[-1]) == "scenario", (step.text, done.stderr)
    assert OLD not in text and not re.search(r"(?m)^\s*@.*\bg\d+\b", text), text


def refused(step, done, path, name):
    said = done.stdout + done.stderr
    if step.term == "refuse":
        assert done.gave("refused") and not path.exists(), (done.outcome, said)
    else:
        assert step.term == "name", step.text
        assert "the capability %s has requirements in groups and requirements in no group" % name in said, said
