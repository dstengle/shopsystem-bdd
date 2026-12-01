"""upgrades' files written in the kind form (b928), each handler a `local` of work_queue_world's table taken before
migration-tools' own, of upgrades' g53, g54 and g63 alone (`group`).
- The upgrade to 0.47.0 (r53): the scenario's things of each kind are files of the given block (`FILES`, by name; a
  second design-decision, capability and vocabulary file with no kind is written beside the block's, `MORE`, and an
  index file is the one a context has). The Thens read the upgrade's one commit: a file changed is in it, as given but
  for its `kind:` line, and in the kind form (module_forms' `kind`); the design-decision in the form already is left
  byte for byte, out of the commit.
- A founding (r54): the index file and the capability `migrate init` kept in its one commit (`FOUNDED`), each in the
  kind form. The bounded context and its pack are upgrades_handlers_base's.
- A relocation (r63, b971): the given block's index file, design-decision and capability where `migrate run` leaves
  them (`RELOCATED`), each in what it staged, for it commits nothing, and in the kind form."""
import re
import sys
from pathlib import Path

from scenarios import migration_tools_handlers as M
from scenarios import module_forms, requested

local = M.local
UNIVERSAL = ("---\nid: capability/example.org/acme/shop/universal\ntitle: Universal conditions\ngroup: guarantees\n"
             "language: codified-2\nretired: []\n---\n\n# Universal conditions\n\n## Behaviour")
THIRD = ("---\nid: design-decision/example.org/acme/shop/one-till\nsummary: \"One till.\"\ndate: 2026-01-01\n"
         "status: superseded\n---\n# 0003. One till")
SHARED = "---\nid: vocabulary/example.org/acme/shop/shared\n---\n# Shared words\n## Terms"
FILES = {("design-decision", 1): "spec/decisions/0001-one-cart.md", ("design-decision", 2): "spec/decisions/0003-one-till.md",
         ("design-decision", 3): "spec/decisions/0002-one-checkout.md", ("capability", 1): "spec/capabilities/checkout.md",
         ("capability", 2): "spec/universal.md", ("vocabulary file", 1): "spec/vocabulary/cart.md",
         ("vocabulary file", 2): "spec/vocabulary/shared.md", ("index file", 1): "spec/index.md",
         ("index file", 2): "spec/index.md"}
MORE = {"spec/decisions/0003-one-till.md": THIRD, "spec/universal.md": UNIVERSAL, "spec/vocabulary/shared.md": SHARED}
FOUNDED = {"index file": "spec/index.md", "capability": "spec/universal.md"}
RELOCATED = {"index file": "spec/index.md", "design-decision": "spec/decisions/0001-a.md",
             "capability": "spec/capabilities/thing.md"}
KEPT = ("design-decision", 3)
KINDS = {kind for kind, _ in FILES}


def group(step):
    """`g53`, `g54` or `g63` of an upgrades scenario of that group, else None."""
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "upgrades" or not M.migration(step):
        return None
    return next((g for g in ("g53", "g54", "g63") if g in found.tags), None)


def thing(np):
    """(kind, number) of a noun phrase such as "the capability c2" of a kind the scenarios hold, or None."""
    found = re.fullmatch(r"(?:(?:the|a|an|this) )?(.+) [a-z](\d+)", np or "")
    return (found.group(1), int(found.group(2))) if found and found.group(1) in KINDS else None


def given_file(step):
    """`a design-decision d2`: a file of the given block, or one of MORE written beside it."""
    if group(step) != "g53" or step.kind not in KINDS:
        return False
    rel = FILES[step.kind, int(re.search(r"\d+$", step.names[0]).group())]
    if rel in MORE:
        M.held(step)[rel] = MORE[rel] + "\n"
    return None


for _kind in (None, *sorted(KINDS)):     # a kind's own first: migration-tools has one of a capability
    local("GivenK", _kind)(given_file)


def given_form(step):
    """`the capability c2 does not conform to the kind form`: what its file, as given, already does."""
    which = group(step)
    if which not in ("g53", "g63") or step.term not in ("conform", "conforms") or thing(step.subject) is None:
        return False
    rel = FILES[thing(step.subject)] if which == "g53" else RELOCATED[thing(step.subject)[0]]
    assert module_forms.kind(M.held(step)[rel], rel), M.held(step)[rel]
    return None


local("GivenDoesNot")(given_form)


def committed(step):
    assert step.context["done"].returncode == 0, M.said(step)
    old = step.context["old"]
    assert len(old.git("log", "--oneline").stdout.splitlines()) == step.context["commits"] + 1
    return old.git("show", "--name-only", "--format=", "HEAD").stdout.split()


def staged(step):
    """The files `migrate run` left staged, its repository's commits as they were."""
    assert step.context["done"].returncode == 0, M.said(step)
    old = step.context["old"]
    assert len(old.git("log", "--oneline").stdout.splitlines()) == step.context["commits"]
    return old.git("diff", "--cached", "--name-only").stdout.split()


def in_form(step, rel):
    text = M.read(step, rel)
    assert not module_forms.kind(text, rel), (module_forms.kind(text, rel), text)
    return text


@local("ThenDoes")
def then(step):
    """A file changed, kept or in the kind form, of a kind the scenarios hold."""
    which = group(step)
    conforms = step.term in ("conform", "conforms")
    what = thing(step.subject if conforms else step.nps[0] if step.nps else "") if which else None
    if what is None:
        return False
    rel = FILES[what] if which == "g53" else (FOUNDED if which == "g54" else RELOCATED)[what[0]]
    files = staged(step) if which == "g63" else committed(step)
    if conforms:
        in_form(step, rel)
    elif which == "g53" and what == KEPT:
        assert step.term in requested.KEEPS, step.term
        assert rel not in files and M.read(step, rel) == M.held(step)[rel], (rel, files)
    elif which == "g53":     # one changed, under whichever of VERBS requested tries: the kept check is not theirs
        assert step.term in requested.VERBS["change"], step.term
        assert rel in files, (rel, files)
        given, text = M.held(step)[rel], in_form(step, rel)
        assert re.sub(r"(?m)^kind: .*\n", "", text, count=1) == given, text
    elif which in ("g54", "g63") and step.term in requested.KEEPS:
        assert rel in files, (rel, files)
    else:
        raise AssertionError("upgrades_handlers_kind takes no Then %s: %s" % (step.term, step.text))
    return None
