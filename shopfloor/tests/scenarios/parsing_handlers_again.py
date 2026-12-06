"""parsing's Then of the K of X said again (r37, b230, `of-relation-again`), read off the logical form `spec parse
--form` printed of design_model_check_worlds_parsing's AGAIN line ("a worktree of a session", then "the worktree of
the session", the row `worktree | of | session | one`): the two name one worktree, a shared image, with its one atom
`of(k, x)` and no second referent of K of the same X beside it."""
import re
import sys
from collections import defaultdict

W = sys.modules["shop_work_queue_world"]
REF = re.compile(r"\b(x\d+): ([a-z][a-z -]*?)[,\]]")
OF = re.compile(r"\bof\((x\d+), (x\d+)\)")


def shared(form):
    """{(kind, x): the referents k of the kind with `of(k, x)`} of a printed logical form."""
    kinds = dict(REF.findall(form))
    out = defaultdict(set)
    for k, x in OF.findall(form):
        out[(kinds.get(k), x)].add(k)
    return out


@W.local("ThenDoes")
def holds(step):
    """The logical form l1 holds the shared image s1: an `of(k, x)` atom, and of each kind and X one referent alone."""
    if sys.modules["vocab"].origin(step.request.node) != "parsing" or step.event != "holds" \
            or not step.subject.startswith("the logical form") or not step.nps[0].startswith("the shared image"):
        return False
    form = step.context["result"].stdout
    images = shared(form)
    assert images, ("no of(k, x) atom", form)
    assert all(len(ks) == 1 for ks in images.values()), ("a second referent of K of one X", form)
    return None
