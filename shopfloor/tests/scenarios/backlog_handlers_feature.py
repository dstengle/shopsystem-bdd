"""items' product feature an item moves forward (r139-r141, i1611): a product feature `p<n>` named `feature-p<n>`
(`said`), held in the product file the When writes (with the id `example.org`, the job `keep-notes` it serves and the
use case `backlog.place feature` it is made of) unless a Given says this product does not hold it; an item that moves
one forward written with `feature: feature-p<n>`; `work feature <item> --under <product feature>` run, and the Thens of
the item's `feature:` and of what a refusal names."""
import re
import sys

from plumbing import layout, plugin_home

F = sys.modules["shop_world_four"]
four, parts = F.four, F.parts
B, W = sys.modules["shop_backlog_world"], sys.modules["shop_work_queue_world"]

ALL = ("items", "backlog", "batches")
JOB = "keep-notes"
STATEMENT = "When a change is wanted, the developer wants it specified, so they can build it."


def said(name):
    """What the scenario's product feature `p<n>` is named by in the product file and on the command line."""
    return "feature-%s" % name


def world(step):
    return step.context.setdefault("product features", {"held": [], "outside": set()})


@four("GivenK", "product feature", *ALL)
def given_feature(step):
    """`a product feature p1`: held by the product unless a Given says it is not."""
    world(step)["held"].append(step.names[0])


@four("GivenDoesNot", "hold", *ALL)
@four("GivenDoesNot", "holds", *ALL)
def given_unheld(step):
    """`this product does not hold the product feature p1`: left out of the product file."""
    found = re.search(r"\bthe product feature (p\d+)", step.text)
    if found is None:
        return False
    world(step)["outside"].add(found.group(1))


@four("GivenDoes", "move forward", *ALL)
@four("GivenDoes", "moves forward", *ALL)
def given_moves(step):
    """`the item i1 moves forward the product feature p1`: the item's file says `feature: feature-p1`."""
    (k1, item), (k2, feature) = parts(step)
    if (k1, k2) != ("item", "product feature"):
        return False
    B.write_item(step, item, feature=said(feature))


def product(step):
    """The product file the Givens describe, written into the repository."""
    if str(plugin_home.SCRIPTS) not in sys.path:
        sys.path.insert(0, str(plugin_home.SCRIPTS))
    import product_store
    w = world(step)
    features = {said(n): {"serves": [JOB], "use_cases": ["backlog.place feature"], "queries": []}
                for n in w["held"] if n not in w["outside"]}
    kept = {"id": "example.org", "actors": ["the developer"], "features": features,
            "jobs": {JOB: {"actors": ["the developer"], "statement": STATEMENT, "needs": []}}}
    path = layout.located(step.repo).product
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(product_store.render(kept), encoding="utf-8")


@four("WhenRuns", "`work feature`", *ALL)
def work_feature(step):
    """The item placed under the product feature the step names."""
    item = re.search(r"\bthe item (i\d+)", step.text).group(1)
    feature = re.search(r"\bthe product feature (p\d+)", step.text).group(1)
    B.index(step)
    product(step)
    B.run_work(step, "feature", B.ident(item), "--under", said(feature))


@four("ThenDoes", "move forward", *ALL)
@four("ThenDoes", "moves forward", *ALL)
def moves(step):
    """The item's file says the product feature, and no other."""
    (k1, item), (k2, feature) = parts(step)
    if (k1, k2) != ("item", "product feature"):
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    got = W.field(B.item_file(step, item), "feature")
    assert got == said(feature), (step.text, got)


@four("ThenDoes", "name", *ALL)
@four("ThenDoes", "names", *ALL)
def names_feature(step):
    """The backlog service names the product feature: an error exit, its name in what `work` said."""
    found = re.search(r"\bthe product feature (p\d+)", step.text)
    if found is None:
        return False
    done = step.context["result"]
    shown = done.stdout + done.stderr
    assert done.returncode != 0 and said(found.group(1)) in shown and "Traceback" not in shown, (step.text, shown)
