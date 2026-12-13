"""What the page of a capability shows beside its text (capability pages, i1556): `main(writer, head, body)`, its purpose
first, its details after it, folded, then its requirements, each one's id a link to its page. `writer` is the page's
(spec_page_html), which notes each link it writes."""
import re

REQUIREMENT = re.compile(r"- \[(r[1-9]\d*)\] ")
STYLE = """
.details{margin:1rem 0;color:#555}.details summary{cursor:pointer}"""


def held(body, live):
    """{the index of a line of a capability's body: the name of the live requirement it writes}; `live`, {its id: the
    requirement}."""
    start = body.index("## Behaviour") if "## Behaviour" in body else len(body)
    return {at: live[found.group(1)].name for at, line in enumerate(body)
            if at > start and (found := REQUIREMENT.match(line)) and found.group(1) in live}


def main(writer, head, body):
    """The HTML of a capability's text, its details folded between its first section, its purpose, and the next."""
    holds = held(body, writer.shop.requirements(writer.page.artifact))
    sections = [at for at, line in enumerate(body) if line.startswith("## ")]
    cut = sections[1] if len(sections) > 1 else len(body)
    return "\n".join([
        writer.blocks(body[:cut]),
        '<details class="details"><summary>Details of the capability</summary>\n%s\n</details>' % writer.fields(head),
        writer.blocks(body[cut:], {at - cut: name for at, name in holds.items()})])
