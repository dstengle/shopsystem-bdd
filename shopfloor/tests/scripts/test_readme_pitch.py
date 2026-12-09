"""The README's pitch (b1072): plugin/README.md, the front page of the published repository shopfloor (decision 0171),
leads with the controlled language. Its sections are there in order, the language before the workflow; the line it
shows refused is refused by `shop spec parse` in the notes example, with the output the page shows, and the valid line
after it parses to the logical form the page shows (b1216); the two lines it shows clashing each parse there and, laid
in a copy of the example, give the `shop spec logic` output the page shows, the L1 alone; the single line it shows
moving a note to a state the lifecycle does not allow gives the L3 the page shows; and each line the page gives as the
fix, laid as its r11, passes the logic check with the output the page shows; the note's lifecycle the page
shows before them is the example module's object note block word for word (b1078); its
basic flow has Claude ready the item, no approval waited on; its Install section has the install lines; and the Skills
and Agents tables are on docs/index.md, not on the README. Every output the page shows is one a command prints."""
import shutil

import pytest
import shop_run
import spec_modules
import toolchain
from docs_testing import EXAMPLE
from plumbing import layout, plugin_home

HEADINGS = ("# shopfloor", "## A requirement and its scenario", "## What it will not let you write",
            "## The basic flow", "## Ports and adapters", "## Three kinds of decisions", "## From conversation to code",
            "## Other distinctive features", "## What the plugin keeps", "## Install",
            "## Where next")
REFUSED = "When the person adds a note with a title and a tag, the notes service shall keep it."
KEPT = "When the person removes a note, the notes service shall set the status of the note to `removed`."
VALID = "When the person adds a note with a title and a tag, the notes service shall keep the note."
CLASHING = ("While the status of a note is `kept`, when the person removes the note, the notes service shall set the "
            "status of the note to `kept`.")
UNDONE = "When the person removes a note, the notes service shall keep the note."
BACKWARD = ("While the status of a note is `removed`, when the person lists the notes, the notes service shall set the "
            "status of the note to `kept`.")
ALLOWED = ("While the status of a note is `removed`, when the person lists the notes, the notes service shall return "
           "the status of the note.")
GROUP = "### [g11] A removed note is kept\nserves: clear-notes\n- [r11] %s\n\n"
MODULE = spec_modules.path(EXAMPLE, "notes-cli")
INSTALL = ("/plugin marketplace add dstengle/shopfloor", "/plugin install shopfloor@shopfloor", "shop tools install")


def readme():
    return plugin_home.README.read_text(encoding="utf-8")


def section(text, heading):
    """The lines of a page's `## ` section, its heading line not among them."""
    rows = text.splitlines()
    start = rows.index(heading) + 1
    end = next((i for i in range(start, len(rows)) if rows[i].startswith("## ")), len(rows))
    return rows[start:end]


def shown(ran):
    """What a terminal shows of a run: its stdout, then its outcome line."""
    return ran.stdout.rstrip("\n").splitlines() + ["outcome: %s" % ran.outcome]


def follows(text, output):
    """Whether a page shows the output's rows one after another (what the session replies, with no `$ ` row: the
    person asks, the session runs the command, b1089)."""
    rows = [r.rstrip() for r in text.splitlines()]
    want = list(output)
    return any(rows[i:i + len(want)] == want for i in range(len(rows)))


def laid(tmp_path_factory, line):
    """A copy of the notes example with a line laid as its group g11."""
    toolchain.require()
    copy = tmp_path_factory.mktemp("pitch") / "notes-cli"
    shutil.copytree(EXAMPLE, copy)
    cap = layout.located(copy).capabilities / "notes.md"
    text = cap.read_text(encoding="utf-8")
    cap.write_text(text.replace("## Dropped", GROUP % line + "## Dropped"), encoding="utf-8")
    return copy


@pytest.fixture(scope="module")
def clashing(tmp_path_factory):
    """A copy of the notes example with the clashing line laid as its group g11."""
    return laid(tmp_path_factory, CLASHING)


def test_the_sections_are_there_in_order_the_language_first():
    headings = [r for r in readme().splitlines() if r.startswith(("# ", "## "))]
    assert headings == list(HEADINGS)


def test_the_line_shown_refused_is_refused_with_the_output_shown():
    toolchain.require()
    ran = shop_run.run("spec", "--root", str(EXAMPLE), "parse", REFUSED)
    assert ran.gave("refused"), ran.stderr
    assert "```refused\n%s\n```" % REFUSED in readme()
    assert follows(readme(), shown(ran)), "\n".join(shown(ran))


def test_the_valid_line_after_the_refused_one_parses_to_the_form_shown():
    toolchain.require()
    ran = shop_run.run("spec", "--root", str(EXAMPLE), "parse", "--form", VALID)
    assert ran.gave("done"), (ran.stdout, ran.stderr)
    assert "```requirement\n%s\n```" % VALID in readme()
    assert readme().index(REFUSED) < readme().index(VALID)
    assert follows(readme(), shown(ran)), "\n".join(shown(ran))


def test_the_clashing_lines_each_parse(clashing):
    for line in (KEPT, CLASHING):
        ran = shop_run.run("spec", "--root", str(clashing), "parse", line)
        assert ran.gave("returned") or ran.gave("done"), (line, ran.stdout, ran.stderr)
        assert "- [r%s] %s" % ("4" if line == KEPT else "11", line) in readme()


def test_the_clash_is_shown_as_spec_logic_finds_it(clashing):
    ran = shop_run.run("spec", "--root", str(clashing), "logic")
    assert ran.gave("failed"), ran.stdout
    assert "L1 notes#r4 and #r11 clash" in ran.stdout
    assert "L3 " not in ran.stdout, ran.stdout
    assert follows(readme(), shown(ran)), "\n".join(shown(ran))


def test_the_line_against_the_lifecycle_is_shown_as_spec_logic_finds_it(tmp_path_factory):
    ran = shop_run.run("spec", "--root", str(laid(tmp_path_factory, BACKWARD)), "logic")
    assert ran.gave("failed"), ran.stdout
    assert "L3 notes#r11 sets the status of a note from `removed` to `kept`" in ran.stdout
    assert "- [r11] %s" % BACKWARD in readme()
    assert follows(readme(), shown(ran)), "\n".join(shown(ran))


@pytest.mark.parametrize("refused, fixed", [(CLASHING, UNDONE), (BACKWARD, ALLOWED)])
def test_each_fix_shown_passes_the_logic_check_with_the_output_shown(tmp_path_factory, refused, fixed):
    ran = shop_run.run("spec", "--root", str(laid(tmp_path_factory, fixed)), "logic")
    assert ran.gave("passed"), ran.stdout
    text = readme()
    at = text.index("- [r11] %s" % fixed)
    assert text.index("- [r11] %s" % refused) < at
    assert follows(text[at:], shown(ran)), "\n".join(shown(ran))


def model_fences(rows):
    """[(row index of the fence, body text)] of every ```model block among a section's rows."""
    out, start = [], None
    for i, row in enumerate(rows):
        if start is None and row.strip() == "```model":
            start = i
        elif start is not None and row.strip() == "```":
            out.append((start, "\n".join(rows[start + 1:i])))
            start = None
    return out


def test_the_note_lifecycle_is_shown_from_the_module_before_the_clashing_lines():
    rows = section(readme(), "## What it will not let you write")
    fences = [(i, body) for i, body in model_fences(rows) if body.startswith("object note\n")]
    assert len(fences) == 1, fences
    at, body = fences[0]
    assert "lifecycle status: kept → removed" in body
    assert "```model\n%s\n" % body in MODULE.read_text(encoding="utf-8")
    assert at < next(i for i, row in enumerate(rows) if row.startswith("- [r11] "))
    assert MODULE.relative_to(plugin_home.HOME).as_posix() in "\n".join(rows[:at])


def test_the_basic_flow_has_claude_ready_the_item():
    step = next(r for r in section(readme(), "## The basic flow") if r.startswith("3. "))
    assert step.startswith("3. **Claude readies the item.**"), step
    assert "You agree" not in "\n".join(section(readme(), "## The basic flow"))


def test_the_install_section_has_the_install_lines():
    rows = "\n".join(section(readme(), "## Install"))
    assert [line for line in INSTALL if line not in rows] == []


def test_the_skills_and_agents_tables_are_on_the_docs_home():
    index = (plugin_home.DOCS / "index.md").read_text(encoding="utf-8").splitlines()
    assert "## Skills" in index and "## Agents" in index
    tables = "\n".join(section("\n".join(index), "## Skills") + section("\n".join(index), "## Agents"))
    names = [p.name for p in plugin_home.SKILLS.iterdir() if (p / "SKILL.md").is_file()]
    names += [p.stem for p in plugin_home.AGENTS.glob("*.md")]
    assert [n for n in sorted(names) if "`shopfloor:%s`" % n not in tables] == []
