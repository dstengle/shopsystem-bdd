"""`channels check rules`: every standing rule of a channel's registry run on every page of the channel, each at the address
the channel gives for it. On stdout, the result and a line each: `- ` a fault, a definite finding that no waiver lets off
or a waiver with no reason; and, no faults, `uncertain: ` a finding the checker is not sure of or a frame of a page it
cannot run in, `unused: ` a waiver that lets off nothing, `not run: ` a rule from a remark, which nothing checks yet,
`holds: ` a rule that was run and has no finding. It gives the exit: 0 passed, 1 failed, 2 refused, with why on
stderr."""
import contextlib
import os
import sys

import channel_file
import registry_file
from accessibility import NoChecker, NotRun
from drawings import NoBrowser, NotLoaded, NotReachable


class Refused(Exception):
    """The rules are not checked: why."""


def check(root, name, checker):
    try:
        channel, registry = _kept(root, name)
        with _checker_needed():
            checker.ready()
            found = _found(channel, _rules(registry, checker), checker)
    except Refused as error:
        print("channels check rules: %s" % error, file=sys.stderr)
        return 2
    faults, noted = results(registry, found)
    print(_result(name, registry, found, faults))
    for line in ["- " + fault for fault in faults] + noted:
        print(line)
    return 1 if faults else 0


def _result(name, registry, found, faults):
    """What the check says of the rules that were run, and of those alone."""
    if faults:
        return "the standing rules of the channel `%s` do not all hold:" % name
    if not registry.packs:
        return "no standing rule of the channel `%s` was run" % name
    return "the standing rules of the channel `%s` %shold on each of its pages%s" % (
        name, "that were run " if registry.remarked else "",
        "" if all(finding.rule for _, finding in found) else ", but for the frames they were not run in")


def results(registry, found):
    """(each fault, each line of what is no fault) of what was found: each (page name, Finding)."""
    faults, uncertain = [], []
    for page, finding in found:
        waivers = [waiver for waiver in registry.waivers if waiver.waives(page, finding)]
        rule = "the standing rule `%s`" % finding.rule if finding.rule else "each standing rule"
        where = "in the frame `%s` of the page `%s`" % (finding.frame, page) if finding.frame else "on the page `%s`" % page
        said = "%s %s: %s" % (rule, where, finding.what)
        if not finding.definite:
            uncertain.append("uncertain: %s%s" % (said, " (waived)" if waivers else ""))
        elif not waivers:
            faults.append(said)
    unused = []
    for waiver in registry.waivers:
        named = "the waiver of the standing rule `%s` on the page `%s`" % (waiver.rule, waiver.page)
        if not waiver.reason:
            faults.append(named + " has no reason")
        if not any(waiver.waives(page, finding) for page, finding in found):
            unused.append("unused: " + named)
    not_run = ["not run: the standing rule `%s`, from the remark `%s`: %s" % (rule.name, rule.quote, rule.holds)
               for rule in registry.remarked]
    with_finding = {finding.rule for _, finding in found}
    holds = ["holds: the standing rule `%s`" % rule for rules in registry.packs.values() for rule in rules
             if rule not in with_finding]
    return faults, uncertain + unused + not_run + holds


def _kept(root, name):
    try:
        channel = channel_file.read(root, name)
    except channel_file.NoChannel as error:
        raise Refused("the channel `%s` does not exist" % name) from error
    except channel_file.Malformed as error:
        raise Refused("the channel `%s` is not of the channel form: %s" % (name, error)) from error
    try:
        return channel, registry_file.read(root, name)
    except registry_file.NoRegistry as error:
        raise Refused("the registry `%s` of the channel `%s` does not exist" % (error, name)) from error
    except registry_file.Malformed as error:
        raise Refused("the registry of the channel `%s` is not of the registry form: %s" % (name, error)) from error


def _rules(registry, checker):
    """The ids of the rules the checker runs, those of its rule pack: a registry that holds another is refused."""
    for pack in registry.packs:
        if pack != checker.pack:
            raise Refused("the rule pack `%s` is not `%s`, the one the accessibility checker runs" % (pack, checker.pack))
    return registry.packs.get(checker.pack, ())


def _found(channel, rules, checker):
    """Each (page name, Finding) of the rules on the pages of the channel; every address is known before one is asked."""
    if not channel.pages:
        raise Refused("the channel `%s` has no page" % channel.name)
    addresses = {page: _address(page, said) for page, said in channel.addresses.items()}
    return [(page, finding) for page, address in addresses.items() for finding in _on(address, rules, checker)]


def _address(page, said):
    address = os.environ.get(said[1:], "") if said.startswith("$") else said
    if not said:
        raise Refused("the channel gives no address for the page `%s`" % page)
    if not address:
        raise Refused("the address `%s` of the page `%s` is not given: set the environment variable %s to where the "
                      "page is served" % (said, page, said[1:]))
    return address


@contextlib.contextmanager
def _checker_needed():
    try:
        yield
    except NoChecker as error:
        raise Refused("there is no accessibility checker `%s`, which the package `%s` installs (requirements.txt says "
                      "how): %s" % (error.checker, error.package, error)) from error
    except NoBrowser as error:
        raise Refused("there is no accessibility checker, as there is no browser `%s` for it, which the package `%s` "
                      "installs (requirements.txt says how): %s" % (error.browser, error.package, error)) from error


def _on(address, rules, checker):
    try:
        return checker.findings(address, rules)
    except NotReachable as error:
        raise Refused("the address `%s` does not answer: %s" % (address, error)) from error
    except NotLoaded as error:
        raise Refused("the address `%s` answers, and its page does not finish loading: %s" % (address, error)) from error
    except NotRun as error:
        raise Refused("the standing rules are not run at the address `%s`: %s" % (address, error)) from error
