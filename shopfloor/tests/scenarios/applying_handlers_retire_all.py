"""Handlers of applying's scenario of an item that retires every requirement of a capability (r76, i1664),
`work_queue_world.local`s tried before applying_handlers' own, each taking only a step of g76 (`mine`). The world,
built at the When (applying_handlers' `applied`) on readiness_world's codified spec with the domain-model fixture
beside it (applying_handlers' `fixture`), so the Givens record nothing: the capability c1 `shelves` of the module
notes, holding the one live requirement `r1`, and its feature f1 `shelves.feature`, committed; the item i1 (`b1`)
retiring `shelves`' `r1`, its only id. The Then reads the specification's files: the apply done, no feature of the
capability left, its removal among the paths the apply changed."""
import sys

from plumbing import layout

A = next(m for m in list(sys.modules.values())
         if str(getattr(m, "__file__", "") or "").endswith("/applying_handlers.py"))   # loaded before this, by name
W, world = A.W, A.world
GROUPS = ("r76",)
NAME = "shelves"
ITEM = "### %s\n\nretired: [r1]" % NAME
CAPABILITY = ("---\nid: capability/example.org/fixture/shelves\nkind: capability\ntitle: Shelves\nnarrator: the person\n"
              "group: service\nmodule: notes\nspecifies: service notes\nlanguage: codified-2\nretired: []\n"
              "unbuilt: []\n---\n\n# Shelves\n\n## Purpose\n\nShelves.\n\n## Behaviour\n\n"
              "### [g1] A note added is filed\n- [r1] When the person adds a note, the notes service shall file the "
              "note.\n")
FEATURE = "# generated from the capability shelves by features generate; do not edit\nFeature: Shelves\n"


def mine(step):
    return A.group(step, GROUPS) is not None


def given(step):
    """A Given of g76: what the world builds at the When."""
    if not mine(step):
        return False
    world(step)


def _world(step):
    A.fixture(step)
    lay = layout.located(step.repo)
    lay.capability(NAME).write_text(CAPABILITY)
    lay.feature(NAME).parent.mkdir(parents=True, exist_ok=True)
    lay.feature(NAME).write_text(FEATURE)
    return ITEM


def requests(step):
    """`the batches service applies the item i1 to the specification s1`: the world built, the item applied."""
    if not mine(step) or step.template != "WhenRequests":
        return False
    A.applied(step, _world)


def then(step):
    """`the specification service does not keep the feature f1`: the apply done, the capability's feature gone from
    the specification and its path among what the apply changed."""
    if not mine(step) or "tree" not in world(step):
        return False
    w, tree = world(step), world(step)["tree"]
    assert w["response"].outcome == "done", w["response"]
    path = layout.located(tree).feature(NAME)
    if step.template == "ThenDoesNot" and step.term in A.KEEPS:
        assert not path.exists(), path.read_text()
        assert layout.located(tree).relative(path) in w["response"].content["changed"], w["response"]
    else:
        raise AssertionError("applying_handlers_retire_all takes no Then %s: %s" % (step.template, step.text))


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
W.local("WhenRequests")(requests)
for _template in ("ThenDoes", "ThenDoesNot"):
    W.local(_template)(then)
