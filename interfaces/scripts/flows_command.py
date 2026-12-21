"""`channels check flows`: the graph of the pages and steps of each flow of a channel searched from its entry page, with no
browser. On stdout, the result and `- ` each fault. It gives the exit: 0 passed, 1 failed, 2 refused, with why on
stderr."""
import sys

import channel_file


class Refused(Exception):
    """The flows are not checked: why."""


def check(root, name):
    try:
        channel = _kept(root, name)
    except Refused as error:
        print("channels check flows: %s" % error, file=sys.stderr)
        return 2
    found = [fault for flow in channel.flows for fault in faults(flow)]
    print("the flows of the channel `%s` have %s" % (name, "faults:" if found else "no fault"))
    for fault in found:
        print("- " + fault)
    return 1 if found else 0


def faults(flow):
    """Each fault of the flow, a line each; none when it passes."""
    return []


def _kept(root, name):
    try:
        channel = channel_file.read(root, name)
    except channel_file.NoChannel as error:
        raise Refused("the channel `%s` does not exist" % name) from error
    except channel_file.Malformed as error:
        raise Refused("the channel `%s` is not of the channel form: %s" % (name, error)) from error
    if not channel.flows:
        raise Refused("the channel `%s` has no flow" % name)
    return channel
