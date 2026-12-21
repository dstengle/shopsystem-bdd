"""What the page of a capability shows beside its text (capability pages, i1556): `main(writer, head, body)`, its purpose
first, then how many of its requirements are built (`counted`) and its details, folded, then its requirements, with an
unbuilt mark beside one that is not built (`mark`). The requirements are arranged (i1565, `arranged`) by the jobs they
serve, each job said once with its job statement, as the product file holds it, over the requirements that serve it; a
requirement's whole title is the link to its page (`Requirement`), and a section that holds
nothing has no heading (`filled`). `writer` is the page's (spec_page_html), which notes each link it writes; what the
page says besides is noted in its `told`, for `--json`, in the order of the file, however the page is arranged."""
import html
import re
from dataclasses import dataclass, field
from itertools import pairwise

import product_store
import spec_read
from plumbing.shop_refused import Refused
from product_layer import name_of

ANCHOR = re.compile(r"<a [^>]*>.*?</a>", re.DOTALL)


@dataclass
class Requirement:
    """A requirement as its capability's page draws it."""
    title: str          # the HTML of its title, the link to its page
    beside: str = ""    # its id and its unbuilt mark
    named: list = field(default_factory=list)       # the HTML of a link for each artifact its title names
    jobs: list = field(default_factory=list)        # the names of the jobs it serves, each once
    text: str = ""      # the HTML of what stands below its title

    def drawn(self, level):
        said = ['<p class="also">%s %s</p>' % (what, ", ".join(shown)) for what, shown in (
            ("Names", self.named),
            ("Also serves the job", ["<strong>%s</strong>" % html.escape(job) for job in self.jobs[1:]])) if shown]
        return '<section class="requirement">\n%s\n</section>' % "\n".join(
            ["<h%d>%s%s</h%d>" % (level, self.title, self.beside, level), *said, self.text])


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


def job_said(statements, job):
    """The HTML of a job: its name, with its job statement where `statements` holds one."""
    statement = statements.get(name_of(job))
    return "<strong>%s</strong>%s" % (html.escape(name_of(job)), ": " + html.escape(statement) if statement else "")


def serving(writer, lines):
    """The HTML of a paragraph, each job a `serves:` line of it names noted once in what the page tells and kept with the
    requirement the paragraph is of, or, of none, said in its place; a `graph:` line of it a paragraph of its own."""
    out, rest = [], [line for line in lines if not line.startswith((spec_read.SERVES, spec_read.GRAPH))]
    graphs = ["<p>%s</p>" % writer.inline(line) for line in lines if line.startswith(spec_read.GRAPH)]
    for job in [job for line in lines if line.startswith(spec_read.SERVES) for job in spec_read.jobs_of(line)]:
        said = {"name": name_of(job), "statement": writer.statements.get(name_of(job)) or None}
        if said not in writer.page.told["jobs"]:
            writer.page.told["jobs"].append(said)
        if writer.requirement is None:
            out.append('<p class="serves">serves the job %s</p>' % job_said(writer.statements, job))
        elif said["name"] not in writer.requirement.jobs:
            writer.requirement.jobs.append(said["name"])
    return "\n".join(out + (["<p>%s</p>" % writer.inline("\n".join(rest))] if rest else []) + graphs)


def requirement(writer, lines, live):
    """The requirement of `lines`, its heading the first; `live`, {its id: the requirement} of the capability's. A heading
    of none of them is drawn as it reads, with no link."""
    found = spec_read.ALONE.match(lines[0])
    held = live.get(found.group(1)) if found else None
    made = writer.requirement = Requirement(writer.inline(found.group(2) if found else lines[0].lstrip("# ")))
    if held:        # a link holds no other: what the title names is linked below it
        writer.link(held.name, held)
        made.beside = ' <small class="id">%s</small>%s' % (found.group(1), mark(writer.page, held))
        made.named = list(dict.fromkeys(ANCHOR.findall(made.title)))
        made.title = writer.around(held.name, re.sub(r"</?a\b[^>]*>", "", made.title))
    made.text = writer.blocks(lines[1:])
    writer.requirement = None
    return made


def arranged(writer, requirements):
    """The HTML of the requirements: below a heading for each job, in the order the file first names them, those
    that serve it first, and where each that stands under another job is; then those that serve none."""
    jobs = list(dict.fromkeys(job for made in requirements for job in made.jobs))
    if not jobs:
        return [made.drawn(3) for made in requirements]
    out = []
    for job in jobs:
        out.append('<h3 class="serves">%s</h3>' % job_said(writer.statements, job))
        out += [made.drawn(4) for made in requirements if made.jobs[:1] == [job]]
        out += ['<p class="also">Served too by %s, under %s</p>' % (made.title, html.escape(made.jobs[0]))
                for made in requirements if job in made.jobs[1:]]
    none = [made.drawn(4) for made in requirements if not made.jobs]
    return out + (["<h3>Serving no job</h3>", *none] if none else [])


def behaviour(writer, body, live, starts):
    """The HTML, in parts, of the lines `body` of the section of the requirements, each starting at one of `starts`."""
    ends = [*starts, len(body)]
    return [writer.blocks(body[:ends[0]]),
            *arranged(writer, [requirement(writer, body[start:end], live) for start, end in pairwise(ends)])]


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
    sections = [at for at, level in writer.headings(body) if level == 2] + [len(body)]
    start = next((at for at in sections[:-1] if body[at] == "## Behaviour"), len(body))
    end = next((at for at in sections if at > start), len(body))
    cut = min([start, *sections[1:2]])
    body = filled(writer, body)
    starts = [at - start for at, level in writer.headings(body) if level == 3 and start < at < end]
    return "\n".join([
        writer.blocks(body[:cut]),
        '<p class="progress">%s</p>' % counted(writer.page.told),
        '<details class="details"><summary>Details of the capability</summary>\n%s\n</details>' % writer.fields(head),
        writer.blocks(body[cut:start]),
        *behaviour(writer, body[start:end], live, starts),
        writer.blocks(body[end:])])
