"""The shop whose work page has something in every list (i1843, `write`): the shop of pages_work_testing with its batches
being built, one with a pull request, the rated items of pages_board_testing, and epics that hold items ready, shaped,
delivered, in a batch and withdrawn, one item in two epics. `EXPECTED` is the whole data of its work page, each list in
the page's order, written out from what the shop's modules say they write, not read from the pages. For
pages_handlers_work_data and `tests/scripts/test_spec_page_work_data.py`.
`asked(root, path)` is what the pages' server answers, over HTTP; `departures(value, schema, contract)` where a value
departs from a schema of an OpenAPI contract, of the words of JSON Schema the pages' contract uses, any other refused."""
import http.client
import threading
from http.server import ThreadingHTTPServer

import pages_batch_testing as B
import pages_board_testing as Q
import pages_front_testing as F
import pages_testing as P
import pages_work_testing as WT
import spec_page_server
from plumbing import layout

PULL = "https://example.com/kitchen/pull/7"
PULLED = "batch-14"
# {an epic: (its title, its status, {an item it holds: its status})}
EPICS = {"epic-30": ("The <hot> meal", "started", {"i8": "ready", "i51": "ready", "i12": "delivered", "i52": "shaped",
                                                    "i16": "withdrawn", "i40": "in-batch"}),
         "epic-31": ("The cold meal", "draft", {"i51": "ready", "i53": "shaped"})}
WAITING = {"i8": "ready", "i10": "ready", "i9": "shaped", "i14": "shaped"}      # pages_front_testing's, unrated


def title(name):
    """The title the shop's modules give the item `name`."""
    if name in Q.RATED:
        return Q.title(name)
    if name in B.ITEMS:
        return B.title(name)
    if name in WAITING and name != "i14":
        return "An item that is %s & waits" % WAITING[name]
    return {"b3": "An item of the earlier id form"}.get(name) or F.title(name)


def _told(name, status):
    return {"name": name, "title": title(name), "status": status}


def _epics(name):
    return [{"name": epic, "title": said} for epic, (said, _, held) in EPICS.items() if name in held]


EXPECTED = {
    "shop": "Kitchen",
    "prioritized": [{**_told(name, status), "epics": _epics(name)} for name, status in Q.PRIORITIZED],
    "upcoming": [{"epic": "epic-6", "title": "A kitchen that works", "to_deliver": [_told("b3", "idea")]},
                 {"epic": "epic-30", "title": EPICS["epic-30"][0], "to_deliver": [
                     _told(name, status) for name, status in EPICS["epic-30"][2].items()
                     if status not in ("delivered", "refused", "withdrawn")]}],
    "building": [{"name": name, "title": name, "status": WT.OPEN[name], "pull_request": PULL if name == PULLED else None,
                  "items": [_told(item, B.ITEMS[item][0]) for item in WT.items()[name]]}
                 for name in sorted(WT.OPEN, key=lambda name: int(name.partition("-")[2]))],
    "completed": [{"name": name, "title": title(name), "batch": batch, "merge_date": day}
                  for name, batch, day in Q.COMPLETED],
    "merged": [{"name": name, "title": name, "merge_date": day} for name, day, _ in F.RECENT[:WT.LAST]],
}


def write(root):
    """The shop written in the context folder `root` and committed."""
    WT.write(root, more=_more)
    plan = layout.located(root).batches / PULLED.partition("-")[2] / "plan.md"
    plan.write_text(plan.read_text().replace("pull_request: \n", "pull_request: %s\n" % PULL))
    assert PULL in plan.read_text()
    P.commit(root)


def _more(root):
    Q.write(root)
    for name, (said, status, held) in EPICS.items():
        P._file(layout.default(root).epics / ("%s.md" % name.partition("-")[2]), "epic", name,
                (("status", status), ("quotes", "[quote-5]"), ("items", "[%s]" % ", ".join(held))),
                "# %s\n\n## Goal\n\nA goal.\n" % said)


def asked(root, path, method="GET", host=None):
    """(the status, the Content-Type, the text) the pages' server of the shop of `root` answers."""
    with ThreadingHTTPServer((spec_page_server.HOST, 0), spec_page_server.handler(root)) as serving:
        threading.Thread(target=serving.serve_forever, daemon=True).start()
        try:
            talk = http.client.HTTPConnection(spec_page_server.HOST, serving.server_port, timeout=30)
            talk.request(method, path, headers={"Host": host} if host else {})
            answer = talk.getresponse()
            return answer.status, answer.getheader("Content-Type"), answer.read().decode()
        finally:
            serving.shutdown()


TYPES = {"object": dict, "array": list, "string": str, "integer": int, "null": type(None)}
WORDS = {"$ref", "type", "properties", "required", "additionalProperties", "items", "enum", "description"}


def departures(value, schema, contract, at="data"):
    """Each place `value` departs from `schema`, a part of `contract`; none where it conforms."""
    assert set(schema) <= WORDS, (at, schema)
    if "$ref" in schema:
        found = contract
        for part in schema["$ref"].removeprefix("#/").split("/"):
            found = found[part]
        return departures(value, found, contract, at)
    types = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
    if not any(isinstance(value, TYPES[kind]) for kind in types):
        return ["%s is no %s" % (at, " or ".join(types))]
    out = ["%s is none of %s" % (at, schema["enum"])] if "enum" in schema and value not in schema["enum"] else []
    if isinstance(value, dict):
        held = schema["properties"]
        assert schema["additionalProperties"] is False and set(schema["required"]) <= set(held), (at, schema)
        out += ["%s lacks %s" % (at, name) for name in schema["required"] if name not in value]
        out += ["%s has %s, of no property" % (at, name) for name in value if name not in held]
        for name in held.keys() & value.keys():
            out += departures(value[name], held[name], contract, "%s.%s" % (at, name))
    elif isinstance(value, list):
        for k, each in enumerate(value):
            out += departures(each, schema["items"], contract, "%s[%d]" % (at, k))
    return out
