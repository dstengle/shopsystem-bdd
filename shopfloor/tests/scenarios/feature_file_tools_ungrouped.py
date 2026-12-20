"""scenarios' capability with a requirement no requirement group has (r59, r60, i1759), written at the When: its
requirement r1 stands under its own heading `### [r1] <title>`, its line the paragraph below it, wrapped, then its
`serves:` line and its given block; of r60, the capability has a requirement of a group beside it. The Thens read the
whole scenario the feature holds of r1, by its title and by its one tag, or the refusal, its reason and that no feature
was written."""
from plumbing import layout

TITLE, TAG = "A shelf is kept as a client gave it", "r1"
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


def refused(step, done, path, name):
    said = done.stdout + done.stderr
    if step.term == "refuse":
        assert done.gave("refused") and not path.exists(), (done.outcome, said)
    else:
        assert step.term == "name", step.text
        assert "the capability %s has requirements in groups and requirements in no group" % name in said, said
