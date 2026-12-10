"""A batch advanced with a task whose item holds only model lines or terms finishes the task itself (batches r368,
i1281), first in its keys' chains: `the item i1 holds no requirement` and `the item i1 holds no chore` make the item
batches_world gives the batch lineless, with no `## Requirements` and no `## Chore`, and its task's branch holds only
the commit that applied it, no kept change citing it: its implementer would have nothing to commit. The When and the
Then are batches' own (`work batch advance --json`, the task's status in the plan)."""
import sys

T, F = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
NOTHING = ("no requirement", "no chore")


def first(template, term):
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def holds_nothing(step):
    """`the item i1 holds no requirement` (or `no chore`): the item lineless and its branch unbuilt."""
    found = parts(step)
    if not found or found[0][0] != "item" or list(step.nps) not in [[n] for n in NOTHING]:
        return False
    T.given(step, "item", found[0][1]).update(lineless=True, unbuilt=True)


for _term in ("hold", "holds"):
    first("GivenDoes", _term)(holds_nothing)
