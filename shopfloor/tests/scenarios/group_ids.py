"""The group id each scenario's requirement had, given back to its tags (i1775): the requirement groups upgrade
(0.86.0) writes each group as its requirement, and a feature generated again tags a scenario with its requirement's id
alone, but the handlers find a scenario's group in other ways than the quoted keys the upgrade rewrites (`origin`'s
moves and `ADDED`, `"g%d" % n`, a pattern `g\\d+`, a world's table). `group_ids.json`, {capability#r<n>: g<n>}, was
written once from the features while they still had groups; each collected scenario that has no group tag gets its
requirement's, in its tags and as a mark, so the handlers find the same worlds. On a spec in groups nothing changes. A
shim: a later item may retire it with the handlers' group ids."""
import json
import re
from functools import cache
from pathlib import Path

import spec_unbuilt
from plumbing import layout

GROUP = re.compile(r"g[1-9]\d*")
REQUIREMENT = re.compile(r"r[1-9]\d*")


@cache
def table(root):
    """{capability#r<n>: g<n>} of the context at `root`."""
    return json.loads((layout.located(root).tests / "scenarios" / "group_ids.json").read_text())


def marks(root):
    """Every group id the table gives, to register as a mark."""
    return sorted(set(table(root).values()), key=lambda g: int(g[1:]))


def groups(scenario, root):
    """The group ids the table gives the requirements a scenario is tagged with, none when it has a group tag."""
    if any(GROUP.fullmatch(t) for t in scenario.tags):
        return []
    cap, found = Path(scenario.feature.filename).stem, table(root)
    return sorted({found["%s#%s" % (cap, t)] for t in scenario.tags
                   if REQUIREMENT.fullmatch(t) and "%s#%s" % (cap, t) in found})


def tag(items, root):
    """Each scenario item's tags, and its marks, given its requirement's group id where it has none."""
    for item in items:
        scenario = spec_unbuilt.scenario_of(getattr(item, "function", None))
        if scenario is None:
            continue
        for gid in groups(scenario, root):
            scenario.tags = {*scenario.tags, gid}
            item.add_marker(gid)
