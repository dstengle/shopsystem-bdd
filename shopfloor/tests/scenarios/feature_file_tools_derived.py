"""scenarios' capability that has a derived requirement (r107, i1600): the domain-model fixture
(tests/scripts/fixtures/domain-model/: the notes service, which the capability notebook specifies), its notes module
given an aggregate and a use case that takes a note away, written at the When; the capability c1 is notebook, d1 the
requirement `tag/presence/notes.archive`, and the Then reads the whole scenario its feature holds of it. Where a Given says a
use case reads an element (r106, i1884) the notes module has a query instead, and d1 is `note/whole/notes.list`; its feature
holds the requirements' scenarios and none of d1."""
import re
import shutil

from plumbing import layout, plugin_home

KIND, NAME = "derived requirement", "notebook"
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
FENCE = "```model\n"
MODEL = "aggregate tag\n  holds: note\nuse case notes.archive: removes note\n"
QUERY, READ = "use case notes.list: reads note\n", "note/whole/notes.list"
SCENARIO = """
  @tag/presence/notes.archive
  Scenario: Refused when the person archives a note that no tag holds
    Given a note n1
    And no tag holds the note n1
    When the person archives the note n1
    Then the notes service refuses this request
    And the notes service names the note n1
"""


def mine(w):
    return KIND in w["kinds"].values()


def queried(w):
    return any(verb in ("read", "reads") for verb, *_ in w["facts"])


def prepare(step, w):
    """The context written, and the capability the command runs on."""
    import spec_modules
    lay = layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    model = next(p for p in spec_modules.files(step.repo) if p.stem == "notes")
    assert FENCE in model.read_text(), model.read_text()
    model.write_text(model.read_text().replace(FENCE, FENCE + (QUERY if queried(w) else MODEL), 1))
    for name in [n for n, k in w["kinds"].items() if k == "capability"]:
        w["values"][name] = NAME
    return [NAME]


def lacks(step):
    """`the scenarios service does not keep the scenario s1`, d1's: the use case gives d1, and the feature written holds the
    scenarios of the requirements and none tagged or titled for d1."""
    given = step.run("spec", "derive", "--use-case", "notes.list")
    assert READ in given.stdout, (given.stdout, given.stderr)
    text = layout.located(step.repo).feature(NAME).read_text()
    tags = [line.strip() for line in text.splitlines() if line.startswith("  @")]
    assert tags and all(re.fullmatch(r"@r\d+", tag) for tag in tags), text
    assert text.count("Scenario: ") == len(tags), text


def has(step):
    """`the derived requirement d1 has the scenario s1`: the feature holds its scenario, whole, after the groups'."""
    text = layout.located(step.repo).feature(NAME).read_text()
    assert text.endswith(SCENARIO) and text.count("Scenario: ") > 1, text
