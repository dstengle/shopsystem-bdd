"""`shop measure review batches --batch <batch>` (b1157, measurement r16): the operational review of the batches since a
batch. Each figure of measure_review_figures followed across the batches' measurements as a trend (its value batch by
batch and how far it moved from the first batch that gives it to the last), each batch whose figure stands apart from
its trend named as an outlier, printed as tables and kept as a record of kind `measurement`,
`.shop/records/measurements/<date>-operational-review-<first>-to-<last>.md`, written again by a review of the same
batches on the same day. Standard library only."""
import json
import statistics

import measure_review_figures
import measure_write
from measure_show import table
from plumbing import shop_files
from plumbing.transcripts import Refused

APART = 3          # an outlier lies further from the trend's median than this many spreads
LEAST = 3          # the fewest values of a figure in which one can stand apart


def trends(measured):
    """[{kind, figure, values: {batch: value}, first, last, moved}] of every figure some batch gives, in the order of
    first appearance; `moved` the change from the first value to the last, a fraction of the first (None when the
    first is 0 or there are fewer than two values)."""
    found = {}
    for batch, figures in measured:
        for kind, figure, value in measure_review_figures.figures(figures):
            entry = found.setdefault(figure, {"kind": kind, "figure": figure, "values": {}})
            entry["values"][batch] = value
    for entry in found.values():
        given = [v for v in entry["values"].values() if v is not None]
        entry["first"], entry["last"] = (given[0], given[-1]) if given else (None, None)
        entry["moved"] = round((given[-1] - given[0]) / given[0], 3) if len(given) > 1 and given[0] else None
    return list(found.values())


def outliers(found):
    """[{figure, batch, value, median}] of each batch whose figure lies further from the median of its trend than
    APART spreads, a spread the largest of the median and the mean absolute deviation (each scaled to a standard
    deviation) and a quarter of the median, so a figure whose values alternate has none; a figure with fewer than
    LEAST values has none."""
    out = []
    for entry in found:
        given = [(b, v) for b, v in entry["values"].items() if v is not None]
        if len(given) < LEAST:
            continue
        middle = statistics.median(v for _, v in given)
        apart = [abs(v - middle) for _, v in given]
        spread = max(1.4826 * statistics.median(apart), 1.2533 * statistics.mean(apart), 0.25 * abs(middle))
        out += [{"figure": entry["figure"], "batch": b, "value": v, "median": middle}
                for b, v in given if v != middle and abs(v - middle) > APART * spread]
    return out


def _moved(entry):
    return "-" if entry["moved"] is None else "%+.0f%%" % (100 * entry["moved"])


def text(batches, found, standing):
    """The trends table, each figure's value batch by batch and how far it moved, then the outliers table."""
    rows = [[e["figure"]] + ["-" if e["values"].get(b) is None else e["values"][b] for b in batches] + [_moved(e)]
            for e in found]
    lines = "trends\n%s\n" % table(["figure"] + batches + ["moved"], rows)
    apart = [[o["figure"], o["batch"], o["value"], o["median"]] for o in standing]
    return lines + "\noutliers\n%s\n" % (table(["figure", "batch", "value", "median"], apart) if apart else "none")


def review(root, since, date):
    """The operational review of the batches from `since` on, kept as its record: (its path, the printed text)."""
    measured = measure_review_figures.measurements(root, since)
    batches = [b for b, _ in measured]
    found = trends(measured)
    standing = outliers(found)
    name = "operational-review-%s-to-%s" % (batches[0], batches[-1])
    try:
        context = shop_files.context_path(root)
    except shop_files.Refused as why:
        raise Refused(str(why)) from None
    shown = text(batches, found, standing)
    body = {"since": since, "batches": batches, "date": date, "trends": found, "outliers": standing}
    record = ("---\nid: measurement/%s/%s-%s\nkind: measurement\nabout: bounded-context/%s\ndate: %s\n---\n\n"
              "# Operational review of %s to %s\n\n```\n%s```\n\n```json\n%s\n```\n"
              % (context, date, name, context, date, batches[0], batches[-1], shown, json.dumps(body, indent=2)))
    path = measure_write.path_of(root, name, date)
    measure_write.write(path, record)
    return path, shown
