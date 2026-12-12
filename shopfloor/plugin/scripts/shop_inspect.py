"""`work inspect` (b866, b990, shop r8-r13): whether the shop keeps every part of its configuration. It fails the check
naming every part that is missing or wrong at once, each with the command that mends it (`found`), else it passes: the
context configuration `.shop/contexts.toml` while it keeps no bounded context (r12) or is out of its form (shop_contexts,
r13), each kept id out of the context id form (r8), and the plugin version file at its place in the context's layout
(`.shop/plugin-version` by default, b1045), this repository named while it has none (r9), the file while it holds no
version (r10), read as `migrate upgrade` reads it, and each agent role and node setting of the delivery settings, and
their driver setting, out of form (r23, r25-r27, agent_models; r28, driver_setting).
It reads only, and no batch, hook or `spec check` runs it. Where a product's layer lives is the person's to say, so
the product file is not inspected (b975)."""
import sys
from pathlib import Path

import agent_models
import driver_setting
import shop_contexts
from plumbing import domain_envelope, layout
from plumbing.domain_envelope import Response
from plumbing.shop_refused import Refused
from product_map import conformed

KEEP = "`shop work context keep bounded-context/<domain>/<path>`"
WRITE = "write the release the repository is on in it, one line, commit the file, then run `shop migrate upgrade`"


def contexts(root):
    """The findings of the context configuration, each a (what it names, message)."""
    part = "context configuration:%s" % shop_contexts.rel(root)
    try:
        kept = shop_contexts.kept(root)
    except Refused as why:
        return [(part, "the context configuration %s; correct the file, then keep each bounded context with %s"
                 % (why, KEEP))]
    if not kept:
        return [(part, "the context configuration %s keeps no bounded context: keep each with %s"
                 % (shop_contexts.rel(root), KEEP))]
    return [found for ident in kept for found in unformed(root, ident)]


def unformed(root, ident):
    """The finding of a kept id out of the context id form (the check `work context keep` makes, b650), else none."""
    try:
        conformed(ident, "id:%s" % ident)
    except Refused as why:
        return [("id:%s" % ident, "%s: take its line out of %s, then keep the bounded context under its id of the form "
                 "with %s" % (why, shop_contexts.rel(root), KEEP))]
    return []


def version(root):
    """The finding of the plugin version file at its place in the context's layout, missing or holding no version.
    The upgrade takes a repository with no file for one of UNRECORDED and runs every step, so a later one that lost
    its file writes the release first."""
    from upgrades.migrate_upgrade import UNRECORDED, no_version, refusal
    lay = layout.located(root)
    rel = lay.relative(lay.plugin_version)
    if not lay.plugin_version.is_file():
        return [("repository:%s" % root.resolve(), "this repository %s has no plugin version file %s; %s (only a "
                 "repository of %s or before, which never had the file, runs it without writing one)"
                 % (root.resolve(), rel, WRITE, UNRECORDED))]
    held = no_version(root)
    if held:
        return [("plugin version file:%s" % rel, "the plugin version file %s; %s" % (refusal(held, root), WRITE))]
    return []


def agents(root):
    """The finding of each agent role of the settings file's `[agents]` outside the delivery settings form, naming
    the role (r23, i1224): its agent model, agent effort (r25) or plugin agent (r26)."""
    return [("agent role:%s" % role, mended(root, message, "agents.%s" % role, agent_models.ROLE_FORM))
            for role, message in agent_models.problems(agent_models.read(root))]


def nodes(root):
    """The finding of each node setting of the settings file's `[nodes]` outside the delivery settings form, naming the
    node setting (r27, i1459): one of its three out of form, or an operation bound to no plugin agent."""
    data = agent_models.read(root)
    return [("node setting:%s" % op, mended(root, message, "nodes.%s" % op, agent_models.NODE_FORM))
            for op, message in (agent_models.node_problems(data, agent_models.agent_nodes(root)) if "nodes" in data
                                else [])]


def driver(root):
    """The finding of the settings file's driver setting outside the delivery settings form, naming it (r28, i1475)."""
    wrong = driver_setting.problem(agent_models.read(root))
    return [("driver setting:%s" % driver_setting.SETTING,
             mended(root, wrong, driver_setting.SETTING, driver_setting.DRIVER_FORM))] if wrong else []


def mended(root, message, setting, form):
    lay = layout.located(root)
    return ("%s, in %s; set it with `shop work settings set '%s' '<value>'`, its value %s, or take it out"
            % (message, lay.relative(lay.delivery), setting, form))


def found(root):
    """Every part of the shop's configuration that is missing or wrong, each a (what it names, message)."""
    return contexts(root) + version(root) + agents(root) + nodes(root) + driver(root)


def cmd_inspect(args):
    findings = found(Path(args.root))
    for _, message in findings:
        print("failed: %s" % message, file=sys.stderr)
    if findings:
        return Response("failed", None, [domain_envelope.error(message, [name]) for name, message in findings])
    passed = "the shop keeps every part of its configuration"
    print(passed)
    return Response("passed", passed)


def add_parser(sub):
    sub.add_parser("inspect", help="check that the shop keeps every part of its configuration, naming each part "
                                   "that is missing or wrong")


COMMANDS = {"inspect": cmd_inspect}
