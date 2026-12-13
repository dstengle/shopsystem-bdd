"""The README and Getting started tell one story (b1138): one platform story, Linux x86_64 or macOS on Apple
silicon, else a devcontainer, on the README, Getting started and troubleshooting, with `$SHOPSYSTEM_GF` left to the commands reference; the README's
requirement section leads with the notes example's r4 and its scenario, as Getting started does, and its domain-model
paragraph is under Ports and adapters; one front door, `/tutorial` to be guided or set up your own, in the README's
Install and in Getting started; `gh auth login` named once on each page as the one command the person types; and
Getting started's set-up step says a batch needs a remote `origin` and gh logged in."""
from plumbing import plugin_home

PAGES = {"README": plugin_home.README, "getting-started": plugin_home.DOCS / "getting-started.md",
         "troubleshooting": plugin_home.DOCS / "troubleshooting.md"}
R4 = "- [r4] When the person removes a note, the notes service shall set the status of the note to `removed`."
R4_THEN = "    Then the notes service sets the status of the note n1 to `removed`"
FRONT_DOOR = "`/tutorial`"


def text(name):
    return PAGES[name].read_text(encoding="utf-8")


def section(page, heading):
    """The text of a page's section, from its heading to the next heading of the same level."""
    rows = page.splitlines()
    level = heading.split(" ")[0] + " "
    start = rows.index(heading) + 1
    end = next((i for i in range(start, len(rows)) if rows[i].startswith(level)), len(rows))
    return "\n".join(rows[start:end])


def heading_of(page, prefix):
    return next(r for r in page.splitlines() if r.startswith(prefix))


def test_no_page_names_the_gf_variable_each_says_devcontainer():
    for name in PAGES:
        assert "SHOPSYSTEM_GF" not in text(name), name
    for said in (section(text("README"), "## Install"),
                 section(text("getting-started"), heading_of(text("getting-started"), "## 1. ")),
                 section(text("troubleshooting"), "### `shop tools probe` says a grammar tool is missing")):
        assert "devcontainer" in said and "macOS on Apple silicon" in said, said


def test_the_requirement_section_leads_with_the_notes_example():
    readme = section(text("README"), "## A requirement and its scenario")
    assert R4 in readme and R4_THEN in readme
    assert "docs/examples/notes-cli" in readme
    assert R4 in text("getting-started") and R4_THEN in text("getting-started")


def test_the_domain_model_paragraph_is_under_ports_and_adapters():
    assert "names one element of" not in section(text("README"), "## A requirement and its scenario")
    assert "names one element of" in section(text("README"), "## Ports and adapters")


def test_one_front_door_in_the_readme_install_and_getting_started():
    for page in (section(text("README"), "## Install"), text("getting-started")):
        door = [s for s in page.replace("\n", " ").split(". ") if FRONT_DOOR in s]
        assert len(door) == 1, door
        assert "Set up this repository" in door[0], door[0]


def test_gh_auth_login_is_named_once_as_the_one_command_typed():
    for name in ("README", "getting-started"):
        page = text(name)
        assert page.count("gh auth login") == 1, name
        at = page.replace("\n", " ").find("gh auth login")
        assert "one command" in page.replace("\n", " ")[max(0, at - 200):at + 200], name


def test_the_set_up_step_says_a_batch_needs_origin_and_gh():
    step = section(text("getting-started"), heading_of(text("getting-started"), "## 3. "))
    flat = step.replace("\n", " ")
    assert "`origin`" in flat and "gh" in flat and "logged in" in flat
