"""Getting started is a conversation (b1086): each step is what the person types and what the session replies. No line
of docs/getting-started.md names a command of the plugin (`shop work`, `shop spec` ... or `scripts/shop`) or begins
with a `$ ` prompt; the two /plugin lines the person types to install it are there. The commands are
docs/reference/commands.md's, and the walk with every command is docs/tutorial.md's."""
import re

from plumbing import plugin_home

PAGE = plugin_home.DOCS / "getting-started.md"
COMMAND = re.compile(r"\bshop (work|spec|tools|migrate|features|measure)\b|scripts/shop")
INSTALL = ("/plugin marketplace add dstengle/shopfloor", "/plugin install shopfloor@shopfloor")


def lines():
    return PAGE.read_text(encoding="utf-8").splitlines()


def test_no_line_names_a_command_of_the_plugin():
    named = ["%d: %s" % (n, line) for n, line in enumerate(lines(), 1) if COMMAND.search(line)]
    assert named == [], "docs/getting-started.md names a command:\n" + "\n".join(named)


def test_no_line_is_a_prompt():
    prompts = ["%d: %s" % (n, line) for n, line in enumerate(lines(), 1) if line.startswith("$ ")]
    assert prompts == [], "docs/getting-started.md shows a command prompt:\n" + "\n".join(prompts)


def test_the_install_lines_are_the_person_s_own():
    text = lines()
    assert [line for line in INSTALL if line not in text] == []


def test_the_page_points_to_the_commands_and_to_the_tutorial():
    text = PAGE.read_text(encoding="utf-8")
    assert "(reference/commands.md" in text and "(tutorial.md" in text
