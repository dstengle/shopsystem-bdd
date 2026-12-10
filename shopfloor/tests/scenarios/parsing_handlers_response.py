"""parsing's Thens of a response's request (r24, b543), of a replied request (r26, b626) and of a reply result (r41,
i1228), read off the logical form `spec parse --form` printed: of the `response-request` line
(design_model_check_worlds_response's REQUESTING), the response's request of an operation with its parameters as the
trigger's request is read (`request-params`), a `request(e, O, ...)` atom in the response part with a `param` or
`noparam` atom of its event; of the `reply-trigger` line (REPLYING), a `request(r, O, object: x)` atom in the trigger
that the reply's act is on; of the `reply-result` line (RESULTING), a `result(r, x)` atom of that request; of the
`reply-reason` line (REASONED, r47, i1229), a `reason(r, "<reason>")` atom of the request the refusal is on; of the
`response-request` line with no parameter (BARE, r50, i1230), a `request(e, O, ...)` atom in the response part with no
`param` or `noparam` atom of its event."""
import re
import sys

W = sys.modules["shop_work_queue_world"]
REQUEST = re.compile(r"request\((e\d+), [a-z0-9_-]+\.[a-z0-9_-]+, ")


def response(form):
    """The lines of the response part of a printed logical form."""
    lines = form.splitlines()
    at = next((k for k, line in enumerate(lines) if line.strip() == "response"), len(lines))
    return "\n".join(lines[at + 1:])


@W.local("ThenDoes")
def uses(step):
    """The logical form l1 uses `request-params`: its response requests an operation with a parameter."""
    if sys.modules["vocab"].origin(step.request.node) != "parsing" or step.event != "use" \
            or not step.subject.startswith("the logical form") or step.nps[0] != "`request-params`":
        return False
    said = response(step.context["result"].stdout)
    events = REQUEST.findall(said)
    assert any(re.search(r"(no)?param\(%s, " % e, said) for e in events), ("no request with its parameters", said)
    return None


REPLIED = re.compile(r"request\((x\d+), [a-z0-9_-]+\.[a-z0-9_-]+, object: x\d+\)")


@W.local("ThenDoes")
def holds_replied(step):
    """The logical form l1 holds the replied request r2 (b626): a `request(r, O, object: x)` atom of a referent r in its
    trigger, which the reply's act (complete, return, refuse, fail) is on."""
    if sys.modules["vocab"].origin(step.request.node) != "parsing" or step.event != "holds" \
            or not step.subject.startswith("the logical form") or not step.nps[0].startswith("the replied request"):
        return False
    form = step.context["result"].stdout
    trigger = form.split("\n  response")[0]
    refs = REPLIED.findall(trigger)
    assert any(re.search(r"(complete|return|refuse|fail)\(e\d+, subject: x\d+, object: %s\)" % r, trigger)
               for r in refs), ("no reply on a replied request", form)
    return None


RESULT = re.compile(r"\bresult\((x\d+), (x\d+)\)")


@W.local("ThenDoes")
def holds_result(step):
    """The logical form l1 holds the reply result r2 (i1228, `reply-result`): a `result(r, x)` atom in its trigger, r
    the replied request the reply's act is on and x a referent of the trigger other than r."""
    if sys.modules["vocab"].origin(step.request.node) != "parsing" or step.event != "holds" \
            or not step.subject.startswith("the logical form") or not step.nps[0].startswith("the reply result"):
        return False
    form = step.context["result"].stdout
    trigger = form.split("\n  response")[0]
    replied = set(REPLIED.findall(trigger))
    found = [(r, x) for r, x in RESULT.findall(trigger) if r in replied and x != r]
    assert found, ("no result(r, x) of a replied request in the trigger", form)
    assert all(re.search(r"\b%s: [a-z]" % x, trigger) for _, x in found), ("a result no referent of the trigger", form)
    return None


EVERY = re.compile(r"^( *)every \[(x\d+): [^\]]*\]$")


@W.local("ThenDoes")
def holds_fan_out(step):
    """The logical form l1 holds the fan-out f1 (fan-out-request, i1231): in its response an `every [x: K]` box whose
    body holds `request(e, O, ..., object: x)` with a `param` or `noparam` atom of e, one request of each K."""
    if sys.modules["vocab"].origin(step.request.node) != "parsing" or step.event != "holds" \
            or not step.subject.startswith("the logical form") or not step.nps[0].startswith("the fan-out"):
        return False
    lines = response(step.context["result"].stdout).splitlines()
    found = []
    for k, text in enumerate(lines):
        box = EVERY.match(text)
        if box:
            inner = []
            for below in lines[k + 1:]:
                if len(below) - len(below.lstrip()) <= len(box.group(1)):
                    break
                inner.append(below)
            body = "\n".join(inner)
            events = re.findall(r"request\((e\d+), [a-z0-9_-]+\.[a-z0-9_-]+, .*object: %s\b" % box.group(2), body)
            found += [e for e in events if re.search(r"(no)?param\(%s, " % e, body)]
    assert found, ("no request of every K with its parameters", "\n".join(lines))
    return None


REASON = re.compile(r'\breason\((x\d+), "([^"]+)"\)')


@W.local("ThenDoes")
def holds_reason(step):
    """The logical form l1 holds the replied reason r2 (r47, i1229, `reply-reason`): a `reason(r, "<reason>")` atom in
    its trigger, r the replied request a refuse act is on."""
    if sys.modules["vocab"].origin(step.request.node) != "parsing" or step.event != "holds" \
            or not step.subject.startswith("the logical form") or not step.nps[0].startswith("the replied reason"):
        return False
    form = step.context["result"].stdout
    trigger = form.split("\n  response")[0]
    replied = set(REPLIED.findall(trigger))
    found = [r for r, _ in REASON.findall(trigger) if r in replied]
    assert found, ("no reason(r, \"<reason>\") of a replied request in the trigger", form)
    assert all(re.search(r"refuse\(e\d+, subject: x\d+, object: %s\)" % r, trigger) for r in found), (
        "a replied reason of no refusal", form)
    return None


@W.local("ThenDoes")
def holds_response_request(step):
    """The logical form l1 holds the response request r3 (r50, i1230, `response-request` with no parameter): in its
    response a `request(e, O, subject: D, object: x)` atom, O an operation's qualified id, with no `param` or `noparam`
    atom of e."""
    if sys.modules["vocab"].origin(step.request.node) != "parsing" or step.event != "holds" \
            or not step.subject.startswith("the logical form") or not step.nps[0].startswith("the response request"):
        return False
    said = response(step.context["result"].stdout)
    events = REQUEST.findall(said)
    assert events, ("no request in the response", said)
    assert all(re.search(r"request\(%s, [a-z0-9_-]+\.[a-z0-9_-]+, subject: x\d+, object: x\d+\)" % e, said)
               for e in events), ("a request with no subject or object", said)
    assert not any(re.search(r"(no)?param\(%s, " % e, said) for e in events), ("a request with parameters", said)
    return None


@W.local("ThenDoes")
def fan_out_holds(step):
    """The fan-out f1 holds the restriction r2 (rc-whose-and, i1344): the response's `every [x: K]` box over a request
    of x holds two value atoms of x, `T(x) = v`, or more before its `scope`, one of each "whose" clause; the Then
    of r3 checks the same two."""
    if sys.modules["vocab"].origin(step.request.node) != "parsing" or step.event != "holds" \
            or not step.subject.startswith("the fan-out") or not step.nps[0].startswith("the restriction"):
        return False
    lines = response(step.context["result"].stdout).splitlines()
    held = []
    for k, text in enumerate(lines):
        box = EVERY.match(text)
        if not box:
            continue
        below = lines[k + 1:]
        at = next(n for n, line in enumerate(below) if line.strip().startswith("scope"))
        body = "\n".join(below[at:])
        if re.search(r"request\(e\d+, [a-z0-9_-]+\.[a-z0-9_-]+, .*object: %s\b" % box.group(2), body):
            held += [line.strip() for line in below[:at] if re.search(r"\(%s\)" % box.group(2), line)]
    assert len(set(held)) >= 2, ("no fan-out holds two restrictions of its thing", "\n".join(lines))
    return None
