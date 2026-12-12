"""An item that displaces another in batches' pick (b883, batches r447): "the item i1 displaces the item i2" writes
i2 ranked below every other ready item (batches_handlers_limit's `LOW`), with a line of its own (batches_handlers_
applied's `PASS`) and the world's own item `i92` another (batches_handlers_limit's `OWN`), so that v15n leaves neither
out beside i1's and the limit alone decides, each one line of the default size as i1's; and, once the other hooks of
`work batch start` set `.shop/delivery.toml` (batches_handlers_xpass' tests), sets the review limit (`[review] size`)
to the estimates of every other ready item but i1 (batch_estimate's `estimate`): i2's estimate, added to those the
pick took before it with i1 among them, is more than the limit, and without i1's is not: "the item i2 does
not exceed the review limit", once i1 is given back, which batches_handlers_limit takes, keeping i2's line."""
import sys

import backlog_items
import batch_estimate

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
LOW = {"value": "low-value", "urgency": "low-urgency"}      # a score below every other ready item's


@four("GivenDoes", "displace", "batches")
def displaces(step):
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) != ("item", "item"):
        return False
    B.write_item(step, n2, **LOW)
    sys.modules["shop_readiness_world"].give_lines(step, n2, _sibling("batches_handlers_applied").PASS)
    step.context["own_line"] = _sibling("batches_handlers_limit").OWN
    step.context["displaces"] = (n1, n2)
    if limited not in T.BEFORE_START:       # after every handler module's hook, xpass' delivery among them
        T.BEFORE_START.append(limited)


def _sibling(stem):
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/%s.py" % stem))


def limited(step):
    """Under `work batch start`: the review limit the ready items but the displacing one fill."""
    if "displaces" not in step.context:
        return
    displacing, _ = step.context["displaces"]
    ready = [n for n in step.context.get("items", {}) if T.status_of(step, n) == "ready" and n != displacing]
    total = sum(batch_estimate.estimate(backlog_items.find(step.repo, B.ident(n))) for n in ready)
    step.context["delivery"] = step.context.get("delivery", T.DELIVERY) + "\n[review]\nsize = %d\n" % total
