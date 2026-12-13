"""What the page of a capability shows beside its text (capability pages, i1556): `main(writer, head, body)`, its purpose
first, then how many of its requirements are built (`counted`) and its details, folded, then its requirements, each one's
id a link to its page, with an unbuilt mark beside one that is not built (`mark`), and the job statement beside each
job a requirement group serves (`serving`), as the product file holds it. `writer` is the page's
(spec_page_html), which notes each link it writes; what the page says besides is noted in its `told`, for `--json`."""
import html
import re

import product_store
import spec_read
from model_product import name_of
from plumbing.shop_refused import Refused

REQUIREMENT = re.compile(r"- \[(r[1-9]\d*)\] ")
STYLE = """
.details{margin:1rem 0;color:#555}.details summary{cursor:pointer}
.serves{border-left:4px solid #9db8dd;padding-left:.8rem;color:#444}
.unbuilt{background:#fdecc8;color:#5c3c00;border-radius:1rem;padding:.1rem .6rem;font-size:.85rem;white-space:nowrap}"""


def held(body, live):
    """{the index of a line of a capability's body: the name of the live requirement it writes}; `live`, {its id: the
    requirement}."""
    start = body.index("## Behaviour") if "## Behaviour" in body else len(body)
    return {at: live[found.group(1)].name for at, line in enumerate(body)
            if at > start and (found := REQUIREMENT.match(line)) and found.group(1) in live}


def mark(page, requirement):
    """The unbuilt mark of `requirement`, noted in `page`, or nothing when it is built."""
    if requirement.fields["progress"] == "built":
        return ""
    page.told["unbuilt_marks"].append({"for": requirement.name})
    return ' <span class="unbuilt">not built yet</span>'


def statements(root):
    """{a job's name: its job statement} of the jobs of the product; none of a product file that does not read."""
    try:
        return {name_of(job): held["statement"] for job, held in product_store.read(root)["jobs"].items()}
    except Refused:
        return {}


def serving(writer, lines):
    """The HTML of a paragraph, each job a `serves:` line of it names with its job statement beside it, where the
    product holds one, noted once in what the page tells."""
    out, rest = [], [line for line in lines if not line.startswith(spec_read.SERVES)]
    for job in [job for line in lines if line.startswith(spec_read.SERVES) for job in spec_read.jobs_of(line)]:
        said = {"name": name_of(job), "statement": writer.statements.get(name_of(job)) or None}
        if said not in writer.page.told["jobs"]:
            writer.page.told["jobs"].append(said)
        out.append('<p class="serves">serves the job <strong>%s</strong>%s</p>' % (
            html.escape(job), ": " + html.escape(said["statement"]) if said["statement"] else ""))
    return "\n".join(out + (["<p>%s</p>" % writer.inline("\n".join(rest))] if rest else []))


def counted(told):
    """The words that say how many requirements a capability has and how many are built."""
    if not told["requirements"]:
        return "It has no requirement."
    return "Built: %d of %d requirement%s" % (told["built"], told["requirements"], "s" * (told["requirements"] != 1))


def main(writer, head, body):
    """The HTML of a capability's text, its details folded between its first section, its purpose, and the next."""
    live = writer.shop.requirements(writer.page.artifact)
    writer.page.told.update(requirements=len(live), built=sum(r.fields["progress"] == "built" for r in live.values()),
                            unbuilt_marks=[], jobs=[])
    writer.statements = statements(writer.shop.root)
    holds = held(body, live)
    sections = [at for at, line in enumerate(body) if line.startswith("## ")]
    cut = sections[1] if len(sections) > 1 else len(body)
    return "\n".join([
        writer.blocks(body[:cut]),
        '<p class="progress">%s</p>' % counted(writer.page.told),
        '<details class="details"><summary>Details of the capability</summary>\n%s\n</details>' % writer.fields(head),
        writer.blocks(body[cut:], {at - cut: name for at, name in holds.items()})])
