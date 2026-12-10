"""A graph declaration's member lines answer what they request (graphs r71, r72, i1393, decision 0193): each operation
a member requirement's response requests, other than the declaration's own operation, whose outcomes are the graph's
exits (r37), held against the member requirements whose trigger is on its outcomes.

`gaps` gives each operation outcome of such an operation that no member requirement handles (`unanswered`, r71), an
outcome with no refusal reason, and each refusal reason of it that no member requirement has (`unreplied`, r72), a
refusal on no reason having every reason of the operation's refusal. The graph target names both in its notices
(spec_graph_render's), each by the model's refusal reason of the compile: the operation, its outcome and its
reason."""
REFUSED = "refused"
UNANSWERED = "operation outcome no member requirement handles"
UNREPLIED = "replied reason no member requirement has"


def gaps(nodes, read, operation):
    """{unanswered: [{operation, outcome}], unreplied: [{operation, outcome, reason}]} of the Lines `read`, the member
    requirements of the graph declared for `operation`, over the nodes `nodes` ({operation: {outcomes}})."""
    handled = {(x.replied, x.handled()) for x in read if x.replied and x.outcome}
    requested = [op for x in read for op in x.requests if op != operation]
    unanswered, unreplied = [], []
    for op in dict.fromkeys(requested):
        for outcome in nodes[op]["outcomes"]:
            kind, _, reason = outcome.partition(": ")
            if (op, outcome) in handled or (kind == REFUSED and (op, REFUSED) in handled):
                continue
            if reason:
                unreplied.append({"operation": op, "outcome": kind, "reason": reason})
            else:
                unanswered.append({"operation": op, "outcome": kind})
    return {"unanswered": unanswered, "unreplied": unreplied}


def notices(found):
    """The graph target's notice of each gap kind found, naming each operation with its outcome (and its reason)."""
    out = []
    if found.get("unanswered"):
        out.append({"reason": UNANSWERED, "names": [n for g in found["unanswered"]
                                                    for n in (g["operation"], g["outcome"])]})
    if found.get("unreplied"):
        out.append({"reason": UNREPLIED, "names": [n for g in found["unreplied"]
                                                   for n in (g["operation"], g["outcome"], g["reason"])]})
    return out


def text(found):
    """The two gap kinds as the text a person reads, each under its reason."""
    out = ["%s:" % UNANSWERED]
    out += ["  %s: %s" % (g["operation"], g["outcome"]) for g in found.get("unanswered", [])]
    out.append("%s:" % UNREPLIED)
    out += ["  %s: %s: %s" % (g["operation"], g["outcome"], g["reason"]) for g in found.get("unreplied", [])]
    return out
