"""The clusters (capability epics, b1215, decision 0185): `work epic clusters`, a session's read of the ideas in no
epic grouped by their dependency graph, to propose candidate epics to the person. An idea and an idea it depends on
share a cluster, so each cluster is a connected component of the dependencies between those ideas and a lone idea a
cluster of its own; an item in an epic, or one that is not an idea, is left out, so the clusters shrink as epics take
ideas. Clusters are linked by dependencies only, never by capability: each idea is given with the capability it
belongs to (`work place`), the hint for its part of the product. It writes nothing; the system opens no epic itself."""
import json

import backlog_items
import epic
from backlog_view import cell
from epic_roadmap import by_value


def clusters(root):
    """[each cluster: its ideas, each after the ideas of the cluster it depends on and else by value], the largest
    cluster first, then by its lowest item number."""
    held = {name for e in epic.epics(root) for name in e.items}
    ideas = {i.name: i for i in backlog_items.items(root) if i.status == "idea" and i.name not in held}
    joined = {name: name for name in ideas}

    def top(name):
        while joined[name] != name:
            joined[name] = name = joined[joined[name]]
        return name

    for item in ideas.values():
        for prerequisite in item.depends_on:
            if prerequisite in ideas:
                joined[top(item.name)] = top(prerequisite)
    groups = {}
    for name, item in ideas.items():
        groups.setdefault(top(name), []).append(item)
    found = [epic.ordered(group, by_value) for group in groups.values()]
    return sorted(found, key=lambda g: (-len(g), min(backlog_items.number(i.name) for i in g)))


def shown(found):
    """The lines of `work epic clusters`: each cluster's heading, then a row of each of its ideas with its capability."""
    out = []
    for at, ideas in enumerate(found, 1):
        out += ["## Cluster %d (%d idea%s)" % (at, len(ideas), "" if len(ideas) == 1 else "s"), "",
                "| id | capability | value | title |", "|---|---|---|---|"]
        out += ["| %s | %s | %s | %s |" % (i.name, i.capability or "none", i.value or "unrated", cell(i.title))
                for i in ideas] + [""]
    return out or ["No idea is in no epic: there is nothing to cluster."]


def as_dict(found):
    return {"clusters": [{"items": [{"id": i.name, "title": i.title, "capability": i.capability, "value": i.value}
                                    for i in ideas]} for ideas in found]}


def cmd_clusters(args):
    found = clusters(args.root)
    print(json.dumps(as_dict(found)) if args.json else "\n".join(shown(found)))
    return 0
