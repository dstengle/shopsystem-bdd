"""design-model-check's worlds of two lines on one trigger whose responses cannot both happen (consistency r58, r59,
i1298), rows design_model_check_worlds' TABLE takes first, each the domain-model fixture
(design_model_check_worlds_element's) with r1-r5 in thing.md. Precluding: r2 refuses the request on adding a note,
and r1 keeps the note, r3 sets its status, r4 keeps a tag on that trigger, three When lines like r2, so each pair is
an L1; r5 keeps a note archived, on another trigger. Overriding: r2 keeps the note added, and r1, r3, r4, If lines on
that trigger in states that exclude each other, refuse the request: each takes precedence over r2, which spec logic
names with no finding; r5 keeps a note archived."""
import shutil
import sys

import spec_modules
from plumbing import layout

ELEMENT = "shop_design_model_check_worlds_element"     # the module design_model_check_worlds loads before this one

ADD = "When the person adds a note, the notes service shall "
KEPT = "When the person archives a note, the notes service shall keep the note."
PRECLUDING = (ADD + "keep the note.", ADD + "refuse the request.", ADD + "set the status of the note to `active`.",
              ADD + "keep a tag.", KEPT)
REFUSE = ", if the person adds the note, then the notes service shall refuse the request."
OVERRIDING = ("While a note is `active`" + REFUSE, ADD + "keep the note.", "While a note is `draft`" + REFUSE,
              "While a note is `retired`" + REFUSE, KEPT)


def lines(texts):
    """A builder: the fixture's index, model and vocabulary, and `texts` as r1, r2 ... of thing.md."""
    def build(step):
        source, target = layout.located(sys.modules[ELEMENT].FIXTURE), layout.located(step.repo)
        target.spec.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source.index, target.index)
        for folder in (source.spec / spec_modules.NAME, source.vocabulary):
            shutil.copytree(folder, target.spec / folder.name, dirs_exist_ok=True)
        body = "\n\n".join("### [g%d] line %d\n- [r%d] %s" % (k, k, k, line) for k, line in enumerate(texts, 1))
        target.capabilities.mkdir(parents=True, exist_ok=True)
        (target.capabilities / "thing.md").write_text(
            "---\nid: capability/example.org/fixture/domain-model/thing\nkind: capability\ntitle: thing\n"
            "narrator: the person\ngroup: service\nmodule: notes\nspecifies: service notes\nlanguage: codified-2\n"
            "retired: []\n---\n\n# thing\n\n## Purpose\nSomething.\n\n## Behaviour\n\n%s\n" % body)
    return build


IDS = {"r%d" % n: "#r%d" % n for n in range(1, 6)}     # each line by its own id (`#r3`, as an L1 says its second)
ROWS = [
    (("capability has requirement", "requirement preclude requirement", "requirement not preclude requirement"),
     lines(PRECLUDING), IDS),
    (("capability has requirement", "requirement override requirement", "requirement not override requirement"),
     lines(OVERRIDING), IDS),
]
