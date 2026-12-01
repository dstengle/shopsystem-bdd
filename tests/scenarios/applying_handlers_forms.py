"""Handlers of applying's g66 and g68 (r66, b928; r68, b931), `work_queue_world.local`s tried before applying_handlers'
own, each taking only a step of a scenario of those groups (`mine`): an item that makes the module `plots`, a new
capability of its own beside the domain-model fixture's spec, with its model line `object plot` and the term `plot` of
its layer. The Givens record nothing; the When is applying_handlers' `applied`; the Thens read the files the apply changed: the
module's model file kept in the model form and its vocabulary file kept in the vocabulary form (module_forms), and the
two and the new capability's file each kept in the kind form; the modules folder kept is the folder of the model file,
the specification's only one, which holds each of its model files."""
import sys

from scenarios import module_forms

A = next(m for m in list(sys.modules.values())
         if str(getattr(m, "__file__", "") or "").endswith("/applying_handlers.py"))   # loaded before this, by name
W, world = A.W, A.world
GROUPS, MODULE, FOLDER = ("g66", "g68"), "plots", "spec/modules"
BLOCK = """### plots

narrator: a gardener
group: service
purpose: The plots of a garden, each kept by its name.

#### [g1] A plot added is kept
- [r1] When the person adds a note, the notes service shall keep the note.

### plots model

```model
object plot
  attributes: name (text)
```

- **plot** (noun) → object plot. A piece of ground a gardener tends. Plural: plots."""
FILES = {"model file": ("%s/%s.md" % (FOLDER, MODULE), module_forms.model),
         "vocabulary file": ("spec/vocabulary/%s.md" % MODULE, module_forms.vocabulary),
         "capability": ("spec/capabilities/%s.md" % MODULE, lambda text, name: module_forms.capability(text))}


def mine(step):
    return A.group(step, GROUPS) is not None


def given(step):
    """A Given of the two: what its world builds at the When."""
    if not mine(step):
        return False
    world(step)


def requests(step):
    """`the batches service applies the item i1 to the specification s1`: the world built, the item applied."""
    if not mine(step) or step.template != "WhenRequests":
        return False
    A.applied(step, lambda s: A.fixture(s) or BLOCK)


def folder_kept(step, kinds):
    """`the specification service keeps the modules folder m3`: the folder there, and no other of the module files;
    `the modules folder m3 holds the model file m2`: the folder with the module's model file in it."""
    rel, tree = FILES["model file"][0], world(step)["tree"]
    if step.term in ("hold", "holds"):
        assert kinds == ["modules folder", "model file"], kinds
        A.kept(step, rel)
        assert rel in ["%s/%s" % (FOLDER, p.name) for p in (tree / FOLDER).glob("*.md")], step.text
        return
    assert step.term in A.KEEPS, (step.term, step.text)
    held = sorted({p.parent.relative_to(tree).as_posix() for p in (tree / "spec").rglob("notes.md")
                   if p.parent.name.startswith("mod")})
    assert (tree / FOLDER).is_dir() and held == [FOLDER], held


def then(step):
    """`the specification service keeps the model file m2`: plots' model file the apply changed; `the model file m2
    conforms to the model form`, `... to the kind form`: that file in the form; the vocabulary file and the capability
    likewise."""
    if not mine(step) or "tree" not in world(step):
        return False
    kinds = [k for k, _ in sys.modules["shop_world_four"].parts(step)]
    if "modules folder" in kinds:
        return folder_kept(step, kinds)
    what = next(k for k in kinds if k in FILES)
    rel, form = FILES[what]
    text = A.kept(step, rel)
    if step.term in ("conform", "conforms"):
        found = module_forms.kind(text, rel) if step.nps == ["the kind form"] else form(text, MODULE)
        assert not found, (found, text)
    elif step.term not in A.KEEPS:
        raise AssertionError("applying_handlers_forms takes no Then %s %s: %s" % (step.template, step.term, step.text))


for _template in ("GivenK", "GivenK_A", "GivenCode", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
W.local("WhenRequests")(requests)
for _template in ("ThenDoes", "ThenDoesNot"):
    W.local(_template)(then)
