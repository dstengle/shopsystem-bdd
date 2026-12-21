"""scenarios' capability of whose requirement the Givens say no more than that it has one (r95, i1759), written at the
When: its requirement r1 stands under its own heading `### [r1] <title>`, its line the paragraph below it, wrapped, then
its `serves:` line and its given block. The Thens read the whole scenario the feature holds of r1, by its title and by
its one tag."""
from plumbing import layout

TITLE, TAG = "A shelf is kept as a client gave it", "r1"
GIVEN = ["the file `a.txt` holds:", "  one line"]
DATA = '    Given the file `a.txt` holds:\n      """\n      one line\n      """\n'


def mine(w):
    """True when the Givens' only facts are what the capability has: one requirement, and its feature."""
    kinds = w["kinds"]
    facts = [(kinds.get(a) if isinstance(a, str) else a, verb, kinds.get(b) if isinstance(b, str) else b, pos)
             for verb, a, b, pos in w["facts"]]
    return len(facts) == 2 and set(facts) == {("capability", "has", k, True) for k in ("feature", "requirement")}


def wrapped(line):
    """The line over two lines of text, as a paragraph of a capability file is wrapped."""
    words = line.split(" ")
    return " ".join(words[:3]) + "\n" + " ".join(words[3:])


def prepare(step, w, capability, examples, name):
    """The capability written by `capability`, of the catalogue's first example; the name the command runs on."""
    capability(step.repo, "### [%s] %s\n%s\nserves: keep-a-shelf\n\n```given\n%s\n```\n" % (
        TAG, TITLE, wrapped(examples[0][1]), "\n".join(GIVEN)))
    for c in [n for n, k in w["kinds"].items() if k == "capability"]:
        w["values"][c] = name
    return [name]


def then(step, w, name):
    done, path = step.context["result"], layout.located(step.repo).feature(name)
    assert done.returncode == 0, done.stdout + done.stderr
    text = path.read_text()
    tags, title, first = text.split("\n\n", 1)[1].split("\n", 2)
    if step.term == "has" and step.nps[-1].startswith("the requirement title"):     # the requirement's, the scenario's
        assert title == "  Scenario: " + TITLE, text
    elif step.term == "has":
        assert step.nps[-1].startswith("the requirement tag") and tags == "  @" + TAG, text
    else:       # keeps the scenario, its example data first, then its steps; keeps the requirement tag
        assert text.count("Scenario: ") == 1 and first.startswith(DATA) and "    When " in first, text
