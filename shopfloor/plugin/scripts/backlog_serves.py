"""A requirement dedicated to a job on an item (decision 0140, b641; drafting r159, i1779): `work line <item> --serves
<capability>#r<n> <job>`, a live requirement of the capability or one of the item's own, and `work line <item> --into
<capability> [--group <title>] --serves <job> <line>` (or the line before --serves), the requirement the line makes
(one argument, the job, read when the line follows it or --into is given: `_read`, b839), printed before the pair
(drafting r166, b799); a job the product does not hold, while its product file is kept, refused naming the job
(drafting r165, b799), a job held when the product holds one of its name, given by its name or its id, as `spec
check` reads it, and a product file not of the product form checking nothing and named (drafting r167, r168, b803);
each the pair (r<n>, job) under the `serves: [r<n> <job>, ...]` line of the item's block of the capability
(backlog_section), one commit of the item. Laid by `lay` into the requirement's `serves: <job>, ...` line below its
line in the capability file (spec_read reads it, `spec check` its serves fact); a pair a live requirement serves
already, or another open item holds, refused; the pairs of the item's own requirements carried to their new ids by
`renumbered` (backlog_renumber)."""
import re
import sys
from pathlib import Path

import backlog_compose
import product_store
import spec_read
from backlog_items import Refused, commit, find, items, label
from product_layer import name_of

REQUIREMENT = re.compile(r"^(?P<cap>[a-z0-9]+(?:-[a-z0-9]+)*)#(?P<r>r[1-9]\d*)$")


def add_arguments(p):
    p.add_argument("--serves", nargs="+", action="extend", metavar="CAP#rN JOB",
                   help="the requirement `<capability>#r<n>` (a live one, or the item's own) and the job it serves, "
                        "written into the item's block of the capability; with --into and a requirement line (before "
                        "or after it), the job alone, which the line serves")


def given(args):
    return getattr(args, "serves", None) is not None


def _job(root, job):
    """The job and what is said of the product, refused when it is not a job's name or id, and, while the product
    exists (its product file is kept), when the product does not hold it (drafting r165): the reason `job outside the
    product`, naming the job. A job is held when the product holds a job of its name, by its name or its id, as `spec
    check` reads it (product_layer's `name_of`, drafting r168); a product file not of the product form, which `spec
    check` only warns of, checks nothing and is said, naming the file (drafting r167, b803)."""
    if not spec_read.JOB.match(job):
        raise Refused("work line: --serves: %r is not a job's name or id" % job)
    if not (Path(root) / product_store.rel(root)).is_file():
        return job, None
    try:
        jobs = product_store.read(root)["jobs"]
    except Refused as why:
        return job, "work line: --serves: %s; the job %s not checked against the product" % (
            str(why).replace("{names}", product_store.rel(root)), job)
    if name_of(job) not in {name_of(j) for j in jobs}:
        raise Refused("work line: --serves: the product holds no job %s" % job, reason="job outside the product",
                      names=["job:%s" % job])
    return job, None


def requirements(root, capability, block):
    """The ids of the capability's live requirements and of the item's own of it."""
    from backlog_section import capability_file
    own = {r for g in block.groups for r, _ in g.requirements} if block is not None else set()
    if block is not None and block.new:
        return own
    return own | {r.id for g in spec_read.capability(capability_file(root, capability)).groups for r in g.requirements}


def _holder(root, item, capability, rid, job):
    """Another open item whose block of the capability holds the pair (rid, job), or None."""
    from backlog_retract import GONE
    from backlog_section import read
    for other in items(root):
        if other.name != item.name and other.status not in GONE and any(
                b.capability == capability and (rid, job) in b.serves for b in read(other, "the item %s" % other.name)):
            return other
    return None


def dedicate(root, item, capability, rid, job):
    """The pair (rid, job) under the item's block of the capability; nothing committed. Refused, naming the
    requirement, when neither the capability nor the item holds it; and, naming the requirement and the job, when the
    capability's live requirement serves the job already or this item or another open one holds the pair."""
    from backlog_lines import block_of
    from backlog_section import SECTION, capability_file, read, render, takes
    takes(item)
    blocks = read(item, "the item %s" % item.name)
    found = next((b for b in blocks if b.capability == capability), None)
    if rid not in requirements(root, capability, found):
        raise Refused("work line: there is no requirement %s#%s in the capability or in %s"
                      % (capability, rid, label(item)))
    own = {r for g in found.groups for r, _ in g.requirements} if found is not None else set()
    if rid not in own and any(g.id == rid and job in g.serves
                              for g in spec_read.capability(capability_file(root, capability)).groups):
        raise Refused("work line: the requirement %s#%s serves the job %s already" % (capability, rid, job))
    other = item if found is not None and (rid, job) in found.serves else _holder(root, item, capability, rid, job)
    if other is not None:
        raise Refused("work line: %s dedicates the requirement %s#%s to the job %s already"
                      % (label(other), capability, rid, job))
    block = block_of(blocks, capability)
    blocks[blocks.index(block)] = block._replace(serves=tuple(block.serves) + ((rid, job),))
    item.sections[SECTION] = render(blocks)


def _read(args):
    """The words `--serves` took, read as the CLI adapter means them (b839): two, `<capability>#r<n> <job>`, only when
    the first has that form; else one, the job, when a line follows or --into is given, a second word, which
    argparse's nargs='+' takes from the line's place, the requirement line itself. A first word with a `#`, which no
    job has, that is no requirement id is refused, naming it."""
    words = list(args.serves)
    if words and "#" in words[0] and not REQUIREMENT.match(words[0]):
        raise Refused("work line: --serves: %r is not a requirement <capability>#r<n>" % words[0])
    if words and not REQUIREMENT.match(words[0]) and (args.into is not None or len(words) > 1):
        if len(words) > 2 or (len(words) == 2 and args.text is not None):
            raise Refused("work line: --serves takes one job beside a requirement line, not %s" % " ".join(words[1:]))
        if len(words) == 2:
            args.text = words[1]
        args.serves = words[:1]


def cmd(args):
    """`work line <item> --serves ...`: one commit of the item; what it printed."""
    item, added = find(args.root, args.name), None
    _read(args)
    backlog_compose.fill(args)      # a line form among the --serves words (i1744)
    if len(args.serves) == 2 and args.text is None:
        m = REQUIREMENT.match(args.serves[0])       # `_read` leaves two words only when the first is one
        capability, rid = m.group("cap"), m.group("r")
        job, notice = _job(args.root, args.serves[1])
    elif len(args.serves) == 1 and args.text is not None and args.into is not None:
        import backlog_lines
        job, notice = _job(args.root, args.serves[0])
        capability = args.into
        rid = backlog_lines.add_line_to(args.root, item, capability, args.text, args.group, args.in_group).split("#")[1]
        added = "%s#%s %s" % (capability, rid, args.text)
    else:
        raise Refused("work line: --serves takes a requirement <capability>#r<n> and a job, or a job beside a "
                      "requirement line and --into")
    dedicate(args.root, item, capability, rid, job)
    if notice is not None:  # a product not of the product form named, as spec check's w_unformed_product names it
        print(notice, file=sys.stderr)
    commit(args.root, item, "work line: %s %s#%s serves %s" % (label(item), capability, rid, job))
    if added is not None:   # the requirement the line added, named with its job (drafting r166)
        print("%s: %s" % (label(item), added))
    print("%s: %s#%s serves %s" % (label(item), capability, rid, job))
    return 0


def renumbered(block, pairs):
    """The block's pairs, each of the item's own requirements under the id `pairs` moved it to."""
    own = {r for g in block.groups for r, _ in g.requirements}
    moved = {o.split("#")[1]: n.split("#")[1] for o, n in pairs if o.startswith(block.capability + "#")}
    return tuple((moved.get(r, r) if r in own else r, job) for r, job in block.serves)


def line_end(text, rid):
    """Where the line of the requirement `rid`, below its heading, ends in `text`."""
    found = re.search(r"(?m)^### \[%s\] .*$(?:\n(?!serves:|graph:|```|#|[ \t]*$).+)*" % rid, text)
    if found is None:
        raise Refused("there is no requirement %s to serve a job or join a graph in the capability" % rid)
    return found.end()


def lay(text, serves):
    """`text`, a capability file's, with each pair's job on its requirement's `serves:` line, made below its line."""
    for rid, job in serves:
        at = line_end(text, rid)
        rest = text[at + 1:]
        line = rest.split("\n", 1)[0]
        if line.startswith(spec_read.SERVES):
            jobs = spec_read.jobs_of(line)
            new = line if job in jobs else "%s %s" % (spec_read.SERVES, ", ".join(jobs + [job]))
            text = text[:at + 1] + new + rest[len(line):]
        else:
            text = text[:at] + "\n%s %s" % (spec_read.SERVES, job) + text[at:]
    return text
