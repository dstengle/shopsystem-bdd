"""The Thens of features/context-runs.feature (context-runs r1-r41, i1688, i1692, i1693, i1705; decision 0219),
beside context_runs_handlers (`C`), whose Whens run each transaction over stand-in ports that keep its requests in
order: each Then reads those requests in order (each step's request following the one before it, or after it where a
line says it waits) and the run's end, its transaction delivered or its refusal and what it names; a received
transaction refused before any request (r41)."""
import sys

C = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("/context_runs_handlers.py"))]
W = sys.modules["shop_work_queue_world"]
T, ITEM, RESOLUTION, ident, decision_of = C.T, C.ITEM, C.RESOLUTION, C.ident, C.decision_of


def _follows(calls, request, after):
    """Whether a request `request` (a tuple's head) comes right after one `after` names (None: first; a callable:
    the request before it is one it holds)."""
    for k, call in enumerate(calls):
        if call[:len(request)] != request:
            continue
        if after is None and k == 0 or k > 0 and (after(calls[k - 1]) if callable(after) else calls[k - 1][0] == after):
            return True
    return False


def _countered(call):
    return call[0] == "read" and call[2] == "countered"


def _gathered(call):
    """The request before the items of a transaction are shaped: its upstream use cases found, or a port stubbed."""
    return call[0] in ("find", "stub")


def _after(calls, request, before):
    """Whether a request `request` comes anywhere after one that `before` holds."""
    k = next((k for k, c in enumerate(calls) if before(c)), None)
    return k is not None and any(c[:len(request)] == request for c in calls[k + 1:])


def _reads(w, calls, every, name):
    """`the context service reads the state of the transaction <name>`: after its opening (r20), again after a read
    `open` (r21) or, once stubbed, `accepted` (r30), and of every one after a batch run that leaves the items delivered
    (r29)."""
    if " to run the batch " in w["when"]:
        return _after(calls["t1"], ("read", name), lambda c: c[0] == "run")
    was = w["statuses"].get(name)
    after = (lambda c: c[:3] == ("read", name, was)) if was in ("open", "accepted") else (
        lambda c: c[:2] == ("open_transaction", name))
    stubbed = name not in w["doubled"] or _after(every, ("read", name, was), lambda c: c[:2] == ("stub", name))
    return stubbed and _follows(every, ("read", name), after)


def _integrated(w, calls, name):
    """`the context service integrates <name>`: after a read of its upstream transaction `delivered` (r31), or after
    the batch run that leaves its items delivered when every one is (r35)."""
    after = (lambda c: c[0] == "run") if " to run the batch " in w["when"] else (
        lambda c: c[0] == "read" and c[2] == "delivered")
    return _follows(calls.get(name, []), ("integrate", ident(name)), after)


def _upstream(w, text, names):
    """The Thens of a run's upstream transactions and of each transaction that needs one (r16-r24, r29-r35); None
    where `text` is none of them."""
    calls = {n: r[0].calls for n, r in w["runs"].items()}
    every = [c for cs in calls.values() for c in cs]
    if " finds the upstream use cases " in text:     # with the person's answer once asked (r50), else once told (r51)
        i = ident(names[0])
        decision = C.answered_of(i) if C.asks(w) else decision_of(i)
        assert len(names) < 2 or w["bound"].get(names[1], decision) == decision, (w["bound"], decision)
        assert _follows(calls[names[0]], ("find", i, decision), "ask" if C.asks(w) else "tell"), calls
    elif " tells the person about the transaction " in text:      # once designed (r48)
        i = ident(names[0])
        assert _follows(calls[names[0]], ("tell", i, decision_of(i)), "design"), calls
    elif " asks the person about the transaction " in text:      # once designed, not told: If r49 replaces r48 (R9)
        i = ident(names[0])
        assert _follows(calls[names[0]], ("ask", i, decision_of(i)), "design"), calls
        assert not any(c[0] == "tell" for c in calls[names[0]]), calls
    elif " does not open the transaction " in text:
        assert not any(c[:2] == ("open_transaction", names[0]) for c in every), calls
    elif " opens the transaction " in text:
        assert _follows(every, ("open_transaction", names[0], "ctx-%s" % names[0]),
                        lambda c: c[0] in ("find", "open_transaction")), calls
    elif " does not read the state of the transaction " in text:
        assert not any(c[:2] == ("read", names[0]) for c in every), calls
    elif " reads the state of the transaction " in text:
        assert _reads(w, calls, every, names[0]), calls
    elif " stubs the upstream port of the transaction " in text:
        assert _follows(every, ("stub", names[0]), lambda c: c[:2] == ("read", names[0]) and c[2] in (
            "accepted", "delivered")), calls
    elif " does not integrate the transaction " in text:
        assert not any(c[0] == "integrate" for c in calls.get(names[0], [])), calls
    elif " integrates the transaction " in text:
        assert _integrated(w, calls, names[0]), calls
    elif " does not design the transaction " in text:
        assert not _follows(calls[names[0]], ("design", ident(names[0])), _countered), calls
    elif " designs the transaction " in text and "countered" in w["statuses"].values():
        assert _follows(calls[names[0]], ("design", ident(names[0])), _countered), calls
    elif " has the design-decision " in text:
        i = ident(names[0])
        assert ("design", i) in calls[names[0]], calls
        w["bound"][names[1]] = decision_of(i)
    elif " shapes the transaction " in text:
        i = ident(names[0])
        assert _follows(calls[names[0]], ("shape", i, w["bound"].get(names[1], decision_of(i))), _gathered), calls
    else:
        return False
    return None


def _remedied(w, text, calls):
    """The Thens of an integration refused naming an item (r36-r39); None where `text` is none of them."""
    if "names the item" in text:
        refused = w["refused"]
        assert refused is not None and refused.names[0] == "item:%s" % ITEM and ITEM in str(refused), refused
    elif "reports the defect" in text:
        assert _follows(calls, ("report", ITEM), "integrate"), calls
    elif "remedies the item" in text:
        assert _follows(calls, ("remedy", ITEM), "report"), calls
    elif "opens the batch b1" in text and " to remedy " in w["when"]:
        assert _follows(calls, ("open",), "remedy"), calls
    else:
        return False
    return None


def then(step):
    """The requests in order and the run's end, as each Then says (see the module)."""
    if not C.mine(step) or "stand" not in C.world(step):
        return False
    w, text = C.world(step), step.text
    calls, refused, ended = w["stand"].calls, w["refused"], w["ended"]
    if _upstream(w, text, C.NAME.findall(text)) is None or _remedied(w, text, calls) is None:
        return None
    if "refuses the request to run" in text:
        assert refused is not None and calls[-1][0] == w["stand"].failing, (refused, calls)
    elif " refuses " in text:     # this request: a received transaction its running context run holds, not run again
        assert refused is not None and calls == [], (refused, calls)
    elif "names the transaction" in text:
        assert refused is not None and "transaction:%s" % T in refused.names and T in str(refused), refused
    elif "names the batch" in text:
        assert refused is not None and "batch:batch-1" in refused.names and "batch-1" in str(refused), refused
    elif "answers the transaction" in text:
        assert _follows(calls, ("answer", T, "accepted"), None), calls
    elif "designs the transaction" in text:
        assert _follows(calls, ("design", T), "answer"), calls
    elif "opens the batch b1" in text:
        assert _follows(calls, ("open", "batch-1"), "shape"), calls
    elif "opens the batch b2" in text:
        assert _follows(calls, ("open", "batch-2"), "run"), calls
    elif "runs the batch" in text:
        assert _follows(calls, ("run", "batch-1"), "open"), calls
    elif "delivers the transaction" in text:
        after = "integrate" if " to integrate " in w["when"] else "run"     # integrated (r32), else built (r28)
        assert _follows(calls, ("deliver", T, RESOLUTION), after) and calls[-1][0] == "deliver", calls
    elif "runs the transaction" in text:     # received, then run through its first step
        assert _follows(calls, ("answer", T, "accepted"), None), calls
    elif " completes " in text or "exits successfully" in text:      # the request to run, re-keyed, or this one
        assert refused is None and ended == {"id": T, "status": "delivered", "resolution": RESOLUTION}, (
            refused, ended, calls)
    else:
        return False
    return None


for _template in ("ThenDoes", "ThenDoesNot", "ThenPrints", "ThenK_A", "ThenExitsOk"):
    W.local(_template)(then)
for _verb in ("answer", "design", "shape", "find", "stub", "integrate", "report", "remedy", "tell"):  # ask: product's
    sys.modules["vocab"].handler("ThenDoes", _verb)(then)
for _verb in ("open", "design", "read", "integrate"):
    sys.modules["vocab"].handler("ThenDoesNot", _verb)(then)
