"""A capability an item retires (b101, drafting r133-r135, applying r71): one that holds no live requirement.

`work retire capability --capability <capability> --item <item> --design-decision <decision>` keeps `- capability
`<capability>` by design-decision/<slug>` in the item's `### retirements` block (backlog_retire), the slug the last
segment of the decision's id (`design-decision/<slug>` or the full id given); refused naming the capability when the
specification holds no such capability, naming the requirement `<cap>#r<n>` when the capability holds a live one,
naming the capability when no design-decision is given and naming the design-decision when the specification holds
none of it (`retire_capability`). The lay (`lay`) keeps the capability's file and writes `status: retired` and
`retired_by: design-decision/<slug>` into its frontmatter, which model_retired's check reads."""
import re

import model_retired
from backlog_items import Refused, label, one_line
from plumbing import layout

KIND = "capability"
LINE = re.compile(r"^- capability `([a-z0-9]+(?:-[a-z0-9]+)*)` by design-decision/([a-z0-9][a-z0-9-]*)$")
FIELDS = ("status", "retired_by")


def add_parsers(sub):
    p = sub.add_parser("retire", help="retire a part of the specification in an item")
    kinds = p.add_subparsers(dest="retiring", required=True)
    c = kinds.add_parser(KIND, help="retire a capability that holds no live requirement in an item, with the "
                         "design-decision that retires it: its batch keeps the capability with status: retired")
    c.add_argument("--capability", required=True, help="the capability retired")
    c.add_argument("--item", required=True, help="the item b<n> that retires it")
    c.add_argument("--design-decision", dest="design_decision", metavar="DECISION",
                   help="the design-decision that retires it: design-decision/<slug> or its id")


def line(retirement):
    """The retirements block's line of a capability's retirement."""
    return "- capability `%s` by design-decision/%s" % (retirement.what, retirement.module)


def read(text):
    """(capability, slug) of a capability's retirement line, or None."""
    found = LINE.match(text)
    return found.groups() if found else None


def retire_capability(root, name, capability, decision):
    """The retirement of the capability `capability`, which holds no live requirement, kept in the item `name`."""
    from backlog_retire import Retirement, _kept, _opened
    item, blocks = _opened(root, name)
    capability = one_line(capability, "capability").strip()
    path = layout.located(root).capability(capability)
    if not path.is_file():
        raise Refused("work retire capability: the specification holds no capability %s" % capability,
                      reason="capability not in the specification", names=["capability:%s" % capability])
    held = model_retired.live(path)
    if held:
        raise Refused("work retire capability: the capability %s holds the requirement %s; it is retired once it "
                      "holds only retired ids" % (capability, held[0]),
                      reason="requirement of the capability", names=["requirement:%s" % held[0]])
    if not decision or not str(decision).strip():
        raise Refused("work retire capability: the capability %s is retired with the design-decision that retires "
                      "it: --design-decision" % capability,
                      reason="capability with no design-decision", names=["capability:%s" % capability])
    slug = model_retired.slug(one_line(decision, "design-decision"))
    if slug not in model_retired.decision_slugs(root):
        raise Refused("work retire capability: the specification holds no design-decision %s" % slug,
                      reason="design-decision not in the specification", names=["design-decision:%s" % slug])
    return _kept(root, item, blocks, Retirement(KIND, capability, slug))


def _with(head, name, value):
    """The frontmatter text `head` with `name: value`, in place of its own line or before its closing line."""
    if re.search(r"(?m)^%s:" % name, head):
        return re.sub(r"(?m)^%s:.*$" % name, lambda _: "%s: %s" % (name, value), head, count=1)
    return head + "%s: %s\n" % (name, value)


def lay(into, retirement, files):
    """The capability of `retirement` kept in `into/spec` with status: retired, the path changed added to `files`."""
    lay_ = layout.located(into)
    path = lay_.capability(retirement.what)
    if not path.is_file():
        raise Refused("the specification holds no capability %s to retire" % retirement.what)
    text = path.read_text()
    end = text.find("\n---\n", 4) + 1
    head = _with(_with(text[:end], "status", "retired"), "retired_by", "design-decision/%s" % retirement.module)
    path.write_text(head + text[end:])
    files.append(lay_.relative(path))


def cmd(args):
    """`work retire capability`; what was done, printed."""
    item, retirement = retire_capability(args.root, args.item, args.capability, args.design_decision)
    print("%s: retires the capability %s by design-decision/%s" % (label(item), retirement.what, retirement.module))
    return 0


COMMANDS = {"retire": cmd}
