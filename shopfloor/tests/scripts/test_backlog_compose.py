"""A line form given to `work line` (i1744), beyond drafting's scenarios: the item's own model lines and terms count in
the form and stay off the specification, a form beside --retires and among the --serves words, and a text that opens as
a form and is none, or whose slot accepts nothing it holds, refused leaving the item as it was."""
import json

import pytest
import spec_modules
from backlog_testing import git, state, work, write_item
from plumbing import layout
from test_spec_compose import FORM, INDEX, MODEL, TAIL, TERMS

LIVE = "While the status of an item is `idea`, when the person rests, the epics service shall return the item."
CAPABILITY = ("---\nid: capability/example.org/fixture/ticketing\nkind: capability\ntitle: Ticketing\n"
              "narrator: a person\ngroup: service\nmodule: tickets\nspecifies: service epics\nlanguage: codified-2\n"
              "retired: []\nunbuilt: []\n---\n\n# Ticketing\n\n## Purpose\nA person sees the roadmap.\n\n"
              "## Behaviour\n\n### [r1] Rested\n%s\n" % LIVE)
LINE = "W" + TAIL + "an item."


@pytest.fixture
def repo(tmp_path):
    lay = layout.located(tmp_path)
    for path, text in ((lay.index, INDEX), (spec_modules.path(tmp_path, "tickets"), MODEL),
                       (lay.vocabulary / "tickets.md", TERMS), (lay.capability("ticketing"), CAPABILITY)):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    git(tmp_path, "init", "-q", "-b", "main")
    git(tmp_path, "config", "user.name", "t")
    git(tmp_path, "config", "user.email", "t@example.org")
    write_item(tmp_path, "b1", status="shaped")
    return tmp_path


def item(repo):
    return (layout.located(repo).backlog / "b1.md").read_text()


def form(**slots):
    return json.dumps({**FORM, **{k.replace("_", " "): v for k, v in slots.items()}})


def test_the_item_s_own_model_lines_and_terms_count(repo):
    board = form(response_object="board")
    refused, before = work(repo, "line", "b1", "--into", "ticketing", board), state(repo)
    assert refused.gave("refused") and "the form slot response object holds \"board\"" in refused.stderr
    assert work(repo, "line", "b1", "--into", "ticketing", "--model", "object board").gave("done")
    assert work(repo, "line", "b1", "--into", "ticketing", "--term",
                "- **board** (noun) → object board. Items in columns. Plural: boards.").gave("done")
    assert state(repo) != before
    done = work(repo, "line", "b1", "--into", "ticketing", board)
    assert done.gave("done"), done.stderr
    line = "W" + TAIL + "a board."
    assert done.stdout.startswith('b1 "Fix the parser": ticketing#r2 %s\n' % line), done.stdout
    assert "\n%s\n" % line in item(repo) and "#### [r2] " in item(repo) and "{" not in item(repo)
    assert "object board" not in spec_modules.path(repo, "tickets").read_text()


def test_a_form_that_retires_a_live_requirement(repo):
    done = work(repo, "line", "b1", "--retires", "ticketing#r1", form())
    assert done.gave("done"), done.stderr
    assert "\n%s\n" % LINE in item(repo) and "#### [r2] " in item(repo) and "retires: [r2 r1]" in item(repo)


def test_a_form_among_the_serves_words(repo):
    """`--serves <job> <form>`: argparse gives the form to --serves, whose cmd takes it as the line."""
    done = work(repo, "line", "b1", "--into", "ticketing", "--serves", "see-the-roadmap", form())
    assert done.gave("done"), done.stderr
    assert "\n%s\n" % LINE in item(repo) and "#### [r2] " in item(repo) and "{" not in item(repo)


@pytest.mark.parametrize("text, said", [
    ("{", "no JSON"), ('{"verb": "show"}', "no slot verb"), (form(trigger_object="item"), "it accepts: roadmap")])
def test_a_form_refused_leaves_the_item_as_it_was(repo, text, said):
    assert work(repo, "line", "b1", "--into", "ticketing", LINE).gave("done")
    before = state(repo)
    for where in (("--into", "ticketing"), ("--reword", "ticketing#r2"), ("--retires", "ticketing#r1")):
        done = work(repo, "line", "b1", *where, text)
        assert done.gave("refused") and said in done.stderr, (where, done.stdout, done.stderr)
    assert state(repo) == before
