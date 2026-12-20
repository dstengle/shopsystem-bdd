"""Handlers of applying's scenario of an item whose model line adds a value to a model attribute (r80, i1772),
`work_queue_world.local`s tried before applying_handlers' own, each taking only a step of g80 (`mine`). The world,
built at the When (applying_handlers' `applied`) on readiness_world's codified spec with the domain-model fixture
beside it (applying_handlers' `fixture`), so the Givens record nothing: notes' `object note` declares the model
attribute m1 `priority` with the model values m6 `low` and m7 `high`; the item i1 (`b1`) holds a notebook line and the
model line m2, `object note` with the member line m3 `attributes: priority: low | medium | high`, adding the model value
m4 `medium`. The Thens read notes' model file the apply changed: the member line m5, a second attributes line of
`priority`, not kept (one line of the object has the attribute), the model values m6 and m7 kept in it, and m8, a
value neither gave, not kept (its values are the item's three alone, in the item's order), the attribute m1 kept with
the model value m4."""
import sys

A = next(m for m in list(sys.modules.values())
         if str(getattr(m, "__file__", "") or "").endswith("/applying_handlers.py"))   # loaded before this, by name
W, world = A.W, A.world
GROUPS = ("g80",)
ATTRIBUTE, VALUES = "priority", ("low", "medium", "high")
KEPT, ADDED = {"m6": "low", "m7": "high"}, "medium"
NOTEBOOK = ("### notebook\n\n#### [g10] An active note archived is kept\n- [r10] While a note is `active`, when the "
            "person archives the note, the notes service shall keep the note.\n\n### notes model\n\n```model\n"
            "object note\n  attributes: %s: %s\n```" % (ATTRIBUTE, " | ".join(VALUES)))


def mine(step):
    return A.group(step, GROUPS) is not None


def given(step):
    """A Given of g80: what the world builds at the When."""
    if not mine(step):
        return False
    world(step)


def _world(step):
    A.fixture(step)
    return NOTEBOOK


def requests(step):
    """`the batches service applies the item i1 to the specification s1`: the world built, the item applied."""
    if not mine(step) or step.template != "WhenRequests":
        return False
    A.applied(step, _world)


def _attributed(step):
    """The values of each attributes line of `object note` in notes' model file that gives `priority` values."""
    import spec_modules
    from plumbing import layout
    tree = world(step)["tree"]
    text = A.kept(step, layout.located(tree).relative(spec_modules.path(tree, "notes")))
    lines = text.split("```model\n", 1)[1].split("\n```", 1)[0].splitlines()
    at = lines.index("object note")
    end = next((n for n in range(at + 1, len(lines)) if not lines[n].startswith(" ")), len(lines))
    out = []
    for line in lines[at + 1:end]:
        for segment in line.strip().partition("attributes:")[2].split(";") if "attributes:" in line else ():
            name, _, values = segment.partition(":")
            if name.strip() == ATTRIBUTE:
                out.append(tuple(v.strip() for v in values.split("|")))
    return out


def then(step):
    """`the specification service does not keep the member line m5`: one attributes line of the note gives
    `priority`; `keeps the model value m6`: the value among its values; `does not keep the model value m8`: its values
    the item's alone, in the item's order; `the model attribute m1 has the model value m4`: `medium` among them;
    `keeps the model attribute m1`: the one line gives it."""
    if not mine(step) or "tree" not in world(step):
        return False
    kind, name = sys.modules["shop_world_four"].parts(step)[-1]
    found = _attributed(step)
    if step.template == "ThenDoesNot" and step.term in A.KEEPS and kind == "member line":
        assert len(found) == 1, found
    elif step.template == "ThenDoes" and step.term in A.KEEPS and kind == "model value":
        assert any(KEPT[name] in values for values in found), found
    elif step.template == "ThenDoesNot" and step.term in A.KEEPS and kind == "model value":
        assert found == [VALUES], found
    elif step.template == "ThenDoes" and step.term == "has" and kind == "model value":
        assert found and ADDED in found[0], found
    elif step.template == "ThenDoes" and step.term in A.KEEPS and kind == "model attribute":
        assert len(found) == 1, found
    else:
        raise AssertionError("applying_handlers_values takes no Then %s: %s" % (step.template, step.text))


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
W.local("WhenRequests")(requests)
for _template in ("ThenDoes", "ThenDoesNot"):
    W.local(_template)(then)
