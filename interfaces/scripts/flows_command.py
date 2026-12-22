"""`channels check flows`: the graph of the pages and steps of each flow of a channel searched from its entry page, and
back from its done pages, with no browser. On stdout, the result and `- ` each fault. It gives the exit: 0 passed,
1 failed, 2 refused, with why on stderr."""
import sys

import channel_file
import surface_file


class Refused(Exception):
    """The flows are not checked: why."""


def check(root, name):
    try:
        channel = _kept(root, name)
    except Refused as error:
        print("channels check flows: %s" % error, file=sys.stderr)
        return 2
    offers, found = {}, []
    for page in dict.fromkeys(page for flow in channel.flows for page in flow.pages() if page in channel.pages):
        offers[page], unread = _offers(root, page, channel.pages[page])
        found += unread
    found += [fault for flow in channel.flows for fault in faults(flow, channel.pages, offers)]
    print("the flows of the channel `%s` have %s" % (name, "faults:" if found else "no fault"))
    for fault in found:
        print("- " + fault)
    return 1 if found else 0


def faults(flow, pages, offers):
    """Each fault of the flow, a line each; none when it passes. `pages` are those the channel has, each with its places,
    `offers` the operations offered on each of them that a step leaves, by the surfaces of the page that could be read."""
    return _of_pages(flow) + _of_done(flow, pages) + [fault for step in flow.steps for fault in _of_step(step, flow, pages, offers)]


def _of_step(step, flow, pages, offers):
    said = "the step `%s` of the flow `%s`, by the operation `%s`, " % (step.name, flow.name, step.operation)
    out = [said + "%s the page `%s`, which the channel does not have" % (moves, page)
           for moves, page in (("leaves", step.leaves), ("enters", step.enters)) if page not in pages]
    if step.leaves in pages and step.operation not in offers[step.leaves]:
        out.append(said + "leaves the page `%s`, where no surface offers that operation" % step.leaves)
    return out


def reached(flow):
    """The pages got to from the entry page by the steps, the entry page among them, whatever the guard of a step."""
    return _search([flow.entry], [(step.leaves, step.enters) for step in flow.steps])


def finishing(flow):
    """The pages a done page can be got to from by the steps, the done pages among them, whatever the guard of a step."""
    return _search(flow.done, [(step.enters, step.leaves) for step in flow.steps])


def _search(starts, ways):
    """The pages got to from those of `starts`, these among them, by `ways`, each a page and the page after it."""
    found, ahead = set(starts), list(starts)
    while ahead:
        page = ahead.pop()
        after = {to for at, to in ways if at == page} - found
        found |= after
        ahead += after
    return found


def _of_pages(flow):
    """Each page not reached, a done page among them with the task it leaves unfinished, each dead end, and each other page
    reached from which no done page can be."""
    out, got_to, finish, left = [], reached(flow), finishing(flow), {step.leaves for step in flow.steps}
    for page in flow.pages():
        if page not in got_to:
            out.append("the page `%s` of the flow `%s` is not reached from its entry page `%s`%s" % (
                page, flow.name, flow.entry,
                ": it is a done page, so the task `%s` cannot be finished there" % flow.task if page in flow.done else ""))
        if page not in flow.done and page not in left:
            out.append("the page `%s` of the flow `%s` is a dead end: no step leaves it, and it is no done page"
                       % (page, flow.name))
        if page in got_to and page in left and page not in finish:
            out.append("the page `%s` of the flow `%s` cannot be finished from: no done page can be reached from it"
                       % (page, flow.name))
    return out


def _of_done(flow, pages):
    """Each done page reached that has no place; one the channel does not have is a fault of the step that enters it."""
    got_to = reached(flow)
    return ["the page `%s` of the flow `%s` has no place, and it is a done page" % (page, flow.name)
            for page in dict.fromkeys(flow.done) if page in got_to and page in pages and not pages[page]]


def _kept(root, name):
    try:
        channel = channel_file.read(root, name, placed=False)     # a page with no place is a fault, not a refusal
    except channel_file.NoChannel as error:
        raise Refused("the channel `%s` does not exist" % name) from error
    except channel_file.Malformed as error:
        raise Refused("the channel `%s` is not of the channel form: %s" % (name, error)) from error
    if not channel.flows:
        raise Refused("the channel `%s` has no flow" % name)
    return channel


def _offers(root, page, places):
    """The operations the surfaces in the places that could be read offer, each in a state that applies; and the fault of
    each surface that does not exist or cannot be read."""
    surfaces, unread = [], []
    for name in dict.fromkeys(place.surface for place in places):
        try:
            surfaces.append(surface_file.read(root, name))
        except surface_file.NoSurface:
            unread.append("the surface `%s` of the page `%s` does not exist" % (name, page))
        except surface_file.Malformed as error:
            unread.append("the surface `%s` of the page `%s` is not of the surface form: %s" % (name, page, error))
    return {name for surface in surfaces for state in surface.states if state.applies for name in state.offers}, unread
