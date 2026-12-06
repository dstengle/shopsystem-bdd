"""Handlers of applying's scenario of an item that retires a capability (r71, b101), `work_queue_world.local`s tried
before applying_handlers' own, each taking only a step of g71 (`mine`). The world, built at the When (applying_handlers'
`applied`) on readiness_world's codified spec with the domain-model fixture beside it (applying_handlers' `fixture`),
so the Givens record nothing: the capability c1 `shelves` of the module notes, holding only retired ids, and the
design-decision `shelves-retired`; the item i1 (`b1`) holding a line of notebook and the retirement `- capability
`shelves` by design-decision/shelves-retired`. The Thens read the reply's changed paths and the capability's file: kept
in the specification, changed by the apply, its frontmatter `status: retired` and `retired_by:` the decision."""
import sys

from plumbing import layout, shop_files

A = next(m for m in list(sys.modules.values())
         if str(getattr(m, "__file__", "") or "").endswith("/applying_handlers.py"))   # loaded before this, by name
W, world = A.W, A.world
GROUPS = ("g71",)
NAME, SLUG = "shelves", "shelves-retired"
NOTEBOOK = ("### notebook\n\n#### [g10] An active note archived is kept\n- [r10] While a note is `active`, when the "
            "person archives the note, the notes service shall keep the note.\n\n### retirements\n\n"
            "- capability `%s` by design-decision/%s" % (NAME, SLUG))
CAPABILITY = ("---\nid: capability/example.org/fixture/shelves\nkind: capability\ntitle: Shelves\nnarrator: the person\n"
              "group: service\nmodule: notes\nspecifies: service notes\nlanguage: codified-2\nretired: [g1, r1]\n"
              "unbuilt: []\n---\n\n# Shelves\n\n## Purpose\n\nShelves.\n\n## Behaviour\n")
DECISION = ("---\nid: design-decision/example.org/fixture/%s\nkind: design-decision\n"
            "summary: \"Shelves are no longer kept.\"\ndate: 2026-12-06\nstatus: accepted\ntier: judgement\n---\n\n"
            "# Shelves retired\n\n## Decision\n\nShelves are no longer kept.\n" % SLUG)


def mine(step):
    return A.group(step, GROUPS) is not None


def given(step):
    """A Given of g71: what the world builds at the When."""
    if not mine(step):
        return False
    world(step)


def _world(step):
    A.fixture(step)
    lay = layout.located(step.repo)
    lay.capability(NAME).write_text(CAPABILITY)
    lay.decisions.mkdir(parents=True, exist_ok=True)
    (lay.decisions / ("0001-%s.md" % SLUG)).write_text(DECISION)
    return NOTEBOOK


def requests(step):
    """`the batches service applies the item i1 to the specification s1`: the world built, the item applied."""
    if not mine(step) or step.template != "WhenRequests":
        return False
    A.applied(step, _world)


def then(step):
    """`the specification s1 holds the capability c1`: its file there; `keeps the capability c1`: the apply done, the
    file among what it changed; `sets the status of the capability c1 to `retired``: its frontmatter says `status:
    retired` and `retired_by:` the decision."""
    if not mine(step) or "tree" not in world(step):
        return False
    w, tree = world(step), world(step)["tree"]
    assert w["response"].outcome == "done", w["response"]
    path = layout.located(tree).capability(NAME)
    assert path.is_file(), path
    if step.term in A.KEEPS + ("keeps",):
        assert layout.located(tree).relative(path) in w["response"].content["changed"], w["response"]
    elif step.term in ("set", "sets"):
        head = shop_files.frontmatter(path.read_text())[0]
        assert head.get("status") == "retired" and head.get("retired_by") == "design-decision/%s" % SLUG, head
    elif step.term not in ("hold", "holds"):
        raise AssertionError("applying_handlers_retire_capability takes no Then %s: %s" % (step.template, step.text))


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
W.local("WhenRequests")(requests)
for _template in ("ThenDoes", "ThenDoesNot"):
    W.local(_template)(then)
