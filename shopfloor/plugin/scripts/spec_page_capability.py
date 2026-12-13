"""What the page of a capability shows beside its text (capability pages, i1556): `main(writer, head, body)`, its purpose
first, then how many of its requirements are built (`counted`) and its details, folded, then its requirements, with an
unbuilt mark beside one that is not built (`mark`). The requirements are arranged (i1565, `arranged`) by the jobs their
groups serve, each job said once with its job statement, as the product file holds it, over the groups that serve it; a
group's whole title is the link to its requirement's page, its number not drawn (`Group`), and a section that holds
nothing has no heading (`filled`). `writer` is the page's (spec_page_html), which notes each link it writes; what the
page says besides is noted in its `told`, for `--json`, in the order of the file, however the page is arranged."""
import html
import re
from dataclasses import dataclass, field

import product_store
import spec_read
from model_product import name_of
from plumbing.shop_refused import Refused

REQUIREMENT = re.compile(r"- \[(r[1-9]\d*)\] ")
ANCHOR = re.compile(r"<a [^>]*>.*?</a>", re.DOTALL)
STYLE = """
.details{margin:1rem 0;color:#555}.details summary{cursor:pointer}
.serves{border-left:4px solid #9db8dd;padding-left:.8rem;color:#444}h3.serves{margin-top:2.5rem;font-weight:normal}
.requirement h3,.requirement h4{font-size:1.05rem;margin-bottom:.3rem}.requirement ul{margin-top:.3rem}
.id,.also{color:#767676;font-size:.85rem;font-weight:normal}.also{margin:.3rem 0}
.unbuilt{background:#fdecc8;color:#5c3c00;border-radius:1rem;padding:.1rem .6rem;font-size:.85rem;white-space:nowrap}"""


@dataclass
class Group:
    """A requirement group as its page draws it."""
    names: list         # its live requirements
    title: str = ""     # the HTML of its title, the link to the page of its first requirement
    beside: str = ""    # the id and the unbuilt mark of its one requirement; of several, each stands at its own line
    named: list = field(default_factory=list)       # the HTML of a link for each artifact its title names
    jobs: list = field(default_factory=list)        # the names of the jobs it serves, each once
    text: str = ""      # the HTML of what stands below its title

    def drawn(self, level):
        said = ['<p class="also">%s %s</p>' % (what, ", ".join(shown)) for what, shown in (
            ("Names", self.named),
            ("Also serves the job", ["<strong>%s</strong>" % html.escape(job) for job in self.jobs[1:]])) if shown]
        return '<section class="requirement">\n%s\n</section>' % "\n".join(
            ["<h%d>%s%s</h%d>" % (level, self.title, self.beside, level), *said, self.text])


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


def line(writer, requirement, shown, link):
    """The HTML `shown` of the line of `requirement`, `[r<n>] ...`, without its id where its group has that one alone,
    which says it beside the title; else with the id first, the `link` to its page, and its unbuilt mark."""
    ident, marked = requirement.name.partition("#")[2], mark(writer.page, requirement)
    alone = writer.group is not None and len(writer.group.names) == 1
    said = '<small class="id">%s</small>%s' % (ident if alone else link, marked)
    if alone:
        writer.group.beside = " " + said
    return shown.replace("[%s] " % ident, "" if alone else said + " ", 1)


def statements(root):
    """{a job's name: its job statement} of the jobs of the product; none of a product file that does not read."""
    try:
        return {name_of(job): held["statement"] for job, held in product_store.read(root)["jobs"].items()}
    except Refused:
        return {}


def job_said(statements, job):
    """The HTML of a job: its name, with its job statement where `statements` holds one."""
    statement = statements.get(name_of(job))
    return "<strong>%s</strong>%s" % (html.escape(name_of(job)), ": " + html.escape(statement) if statement else "")


def serving(writer, lines):
    """The HTML of a paragraph, each job a `serves:` line of it names noted once in what the page tells and kept with the
    group the paragraph is of, or, of none, said in its place."""
    out, rest = [], [line for line in lines if not line.startswith(spec_read.SERVES)]
    for job in [job for line in lines if line.startswith(spec_read.SERVES) for job in spec_read.jobs_of(line)]:
        said = {"name": name_of(job), "statement": writer.statements.get(name_of(job)) or None}
        if said not in writer.page.told["jobs"]:
            writer.page.told["jobs"].append(said)
        if writer.group is None:
            out.append('<p class="serves">serves the job %s</p>' % job_said(writer.statements, job))
        elif said["name"] not in writer.group.jobs:
            writer.group.jobs.append(said["name"])
    return "\n".join(out + (["<p>%s</p>" % writer.inline("\n".join(rest))] if rest else []))


def group(writer, lines, holds):
    """The requirement group of `lines`, its heading the first; `holds`, the requirement each of them writes."""
    found = spec_read.GROUP.match(lines[0])
    made = writer.group = Group(list(holds.values()))
    title = writer.inline(found.group(2) if found else lines[0].lstrip("# "))
    made.text = writer.blocks([""] + lines[1:], holds)
    writer.group = None
    if made.names:      # a link holds no other: what the title names is linked below it
        made.named = list(dict.fromkeys(ANCHOR.findall(title)))
        title = writer.around(made.names[0], re.sub(r"</?a\b[^>]*>", "", title))
    made.title = title
    return made


def arranged(writer, groups):
    """The HTML of the requirement groups: below a heading for each job, in the order the file first names them, those
    that serve it first, and where each that stands under another job is; then those that serve none."""
    jobs = list(dict.fromkeys(job for made in groups for job in made.jobs))
    if not jobs:
        return [made.drawn(3) for made in groups]
    out = []
    for job in jobs:
        out.append('<h3 class="serves">%s</h3>' % job_said(writer.statements, job))
        out += [made.drawn(4) for made in groups if made.jobs[:1] == [job]]
        out += ['<p class="also">Served too by %s, under %s</p>' % (made.title, html.escape(made.jobs[0]))
                for made in groups if job in made.jobs[1:]]
    none = [made.drawn(4) for made in groups if not made.jobs]
    return out + (["<h3>Serving no job</h3>", *none] if none else [])


def behaviour(writer, body, holds, groups):
    """The HTML, in parts, of the lines `body` of the section of the requirements, its groups starting at `groups`."""
    ends = [*groups, len(body)]
    cut = [(start, end, {at - start: name for at, name in holds.items() if start <= at < end})
           for start, end in zip([0, *ends], ends)]
    (_, first, before), *rest = cut
    return [writer.blocks(body[:first], before),
            *arranged(writer, [group(writer, body[start:end], own) for start, end, own in rest])]


def filled(writer, body):
    """`body` with a blank line in place of each heading with nothing under it but headings like it."""
    body, deeper = list(body), []       # deeper: the levels of the headings that hold something, met from the end
    end = len(body)
    for at, level in reversed(writer.headings(body)):
        if any(text.strip() for text in body[at + 1:end]) or any(below > level for below in deeper):
            deeper = [below for below in deeper if below <= level] + [level]
        else:
            body[at] = ""
        end = at
    return body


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
    sections = [at for at, level in writer.headings(body) if level == 2] + [len(body)]
    start = next((at for at in sections[:-1] if body[at] == "## Behaviour"), len(body))
    end = next((at for at in sections if at > start), len(body))
    cut = min([start, *sections[1:2]])
    body = filled(writer, body)
    groups = [at - start for at, level in writer.headings(body) if level == 3 and start < at < end]

    def within(first, last):
        return {at - first: name for at, name in holds.items() if first <= at < last}
    return "\n".join([
        writer.blocks(body[:cut]),
        '<p class="progress">%s</p>' % counted(writer.page.told),
        '<details class="details"><summary>Details of the capability</summary>\n%s\n</details>' % writer.fields(head),
        writer.blocks(body[cut:start]),
        *behaviour(writer, body[start:end], within(start, end), groups),
        writer.blocks(body[end:], within(end, len(body)))])
