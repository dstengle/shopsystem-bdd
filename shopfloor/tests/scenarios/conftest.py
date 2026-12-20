"""Fixtures every scenario step module shares, and the step vocabulary (design §14.3): the step definitions of the
generated features, the marks registered from the spec, the handlers imported by glob (`world_*.py`,
`*_handlers*.py`) and the U11/U8 checks after each generated scenario, all from `vocab.py`. Frozen after layer 2 of
the GF conversion: a capability adds handlers in `<capability>_handlers*.py`, never here."""
import json
import os
import pathlib
import textwrap

import pytest
import shop_run
from plumbing import plugin_home

from . import group_ids, project_folder, vocab

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPTS = plugin_home.SCRIPTS
HERE = pathlib.Path(__file__).resolve().parent

# b592: no warming of a base (batch_warm) started by a test that runs `work batch merged`; test_batch_opening
# switches it on again for its own test
os.environ["SHOPSYSTEM_NO_WARM"] = "1"


@pytest.fixture
def repo(tmp_path, request):
    """A fresh temporary directory, the root of the repository a scenario builds; of a scenario whose session works
    in a project folder, that folder in it (project_folder, b1063)."""
    return project_folder.repository(tmp_path, request.node)


@pytest.fixture
def context():
    """What a When step leaves for the Then steps."""
    return {}


@pytest.fixture
def run(repo, request):
    """Run one of the scripts (model, features, tools) with this Python; return the completed process.

    `run("spec", "check", "--root", ...)`: the arguments go to the script as given; `cwd` defaults to the repository root.
    In a generated scenario each run is recorded for the U11/U8 checks.
    """
    return vocab.runner(repo, request, SCRIPTS)


def pytest_configure(config):
    """The scenarios' tags (@g1, @r1 ...) are marks: register every one the spec's capability files name, and every
    group id a requirement had (group_ids)."""
    for mark in dict.fromkeys([*vocab.marks(ROOT), *group_ids.marks(ROOT)]):
        config.addinivalue_line("markers", "%s: scenario of %s" % (mark, mark))


def pytest_collection_modifyitems(items):
    """Each scenario given back the group id its requirement had, after the requirement groups upgrade (i1775)."""
    group_ids.tag(items, ROOT)


# --- the repositories design-model-check's scenarios build ---------------------------------------------------
# Paths are the final layout's (spec/, spec/decisions/, features/, .shop/work/, .shop/records/), the only one
# `spec` reads.

PATH = "ex.com/prod/ctx"
CONTEXT = "bounded-context/" + PATH
INDEX = "---\nid: %s\n---\n# ctx\n" % CONTEXT


def full(kind, name):
    """A node's id in full: <kind>/<context path>/<name>."""
    return "%s/%s/%s" % (kind, PATH, name)


THING = full("capability", "thing")
P1 = full("capability-proposal", "p1")
I1 = full("initiative", "i1")
W1 = full("work-item", "w1")
OBS1 = full("observation", "obs-1")


def cap(name, reqs, group="service", retired="[]", rests_on="[]"):
    """The text of a capability file: its Behaviour has `reqs`, one line each."""
    lines = "\n".join(reqs)
    return textwrap.dedent("""\
        ---
        id: capability/%s/%s
        title: %s
        narrator: a client
        group: %s
        rests_on: %s
        retired: %s
        ---

        # %s

        ## Purpose
        Something.

        ## Behaviour
        """ % (PATH, name, name, group, rests_on, retired, name)) + lines + "\n\n## Not yet\n- None.\n"


def feature(name, *scenarios):
    """The text of a feature file: `scenarios` are (tag line, title) pairs."""
    out = ["# formulated from spec/capabilities/%s.md" % name, "Feature: " + name, "  Narrator: a client", ""]
    for tag, title in scenarios:
        out += ["  " + tag, "  Scenario: " + title, "    Given a thing", "    Then it is so", ""]
    return "\n".join(out)


class World:
    """The repository a scenario builds in `repo`, and the way to run `spec` on it."""

    def __init__(self, root):
        self.root = root
        self.write("spec/index.md", INDEX)

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def model(self, *args, python=None, **kwargs):
        """Run `spec --root <repo> <args>`; `python` is the interpreter's command line."""
        return shop_run.run("spec", "--root", self.root, *args, python=python, **kwargs)

    def check_json(self, *args):
        """`spec check --json`: the parsed object, and the process."""
        r = self.model("check", "--json", *args)
        return json.loads(r.stdout), r

    def work_item(self, ident="w1", initiative="i1", name=None, **fields):
        fm = {"id": full("work-item", ident), "kind": "work-item", "part_of": "initiative/" + initiative,
              "status": "drafted", "under": "thing", "check": "true"}
        fm.update(fields)
        body = "".join("%s: %s\n" % (k, v) for k, v in fm.items() if v is not None)
        self.write(".shop/work/%s/%s.md" % (initiative, name or ident), "---\n%s---\n" % body)

    def good(self):
        """One capability whose one requirement has its scenario."""
        self.write("spec/capabilities/thing.md", cap("thing", ["- [r1] **When** asked, `thing` shall answer."]))
        self.write("features/thing.feature", feature("thing", ("@r1", "it answers")))

    def initiative(self, ident="i1", source="[observation/obs-1]", status="started", kind="capability-change"):
        self.write(".shop/work/%s/initiative.md" % ident, textwrap.dedent("""\
            ---
            id: %s
            title: t
            summary: s
            kind: %s
            owner-level: ctx
            status: %s
            priority: 1
            source: %s
            date: 2026-10-15
            ---
            """ % (full("initiative", ident), kind, status, source)))

    def proposal(self, ident="p1", status="drafted", adds="[]", changes="[]", initiative="i1", argues="[thing]",
                 removes="[]", date="2026-10-15"):
        self.write(".shop/work/%s/%s.md" % (initiative, ident), textwrap.dedent("""\
            ---
            id: %s
            kind: capability-proposal
            part_of: initiative/%s
            status: %s
            argues: %s
            adds: %s
            changes: %s
            removes: %s
            date: %s
            ---
            """ % (full("capability-proposal", ident), initiative, status, argues, adds, changes, removes, date)))

    def glossary_proposal(self, ident="p1", status="drafted", initiative="i1", **lists):
        """A glossary-proposal part; `lists` are its adds, changes and removes, each as the text of a list."""
        body = "".join("%s: %s\n" % (k, v) for k, v in lists.items())
        self.write(".shop/work/%s/%s.md" % (initiative, ident),
                   "---\nid: %s\nkind: glossary-proposal\npart_of: initiative/%s\nstatus: %s\n%s---\n"
                   % (full("glossary-proposal", ident), initiative, status, body))

    def observation(self, ident="obs-1"):
        self.write(".shop/records/observations.md", "# Observations\n\n## %s\nabout: %s\nby: someone\ndate: 2026-10-15\n\nSeen.\n"
                   % (full("observation", ident), CONTEXT))


@pytest.fixture
def world(repo):
    """The builder and runner for the repository in `repo`."""
    return World(repo)


@pytest.fixture
def old(repo):
    """migration-tools' repository on the old system (tests/scenarios/migration_old.py)."""
    from .migration_old import Old
    return Old(repo)


# The step vocabulary: definitions for the generated features, the hooks, and the handlers under this directory.
vocab.install(globals(), ROOT, HERE)
