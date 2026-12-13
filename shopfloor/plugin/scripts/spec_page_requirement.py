"""What the page of a requirement shows below its line (capability pages, i1557): `below(writer, name)`, the requirement it
replaced and the one in its place, the item that brought it with the merged batch that delivered the item, its scenario
with a link for the test module that binds it, and the Python files the commits of its item changed. `writer` is the
page's (spec_page_html), which notes each link it writes; the scenarios are noted in the page's `told`, for `--json`.
Where its requirements came from is spec_requirement_history's."""
import html
import re
import textwrap

import features_bindings
import spec_page_code
from features_gherkin import Feature
from plumbing.shop_refused import Refused

NAMED = re.compile(r"(?:.*/)?([a-z0-9-]+)[# ](r[1-9]\d*)")


def others(writer, names):
    """The HTML of a link for each requirement of `names` the shop knows, with its title; of one whose words are lost, to
    its own address all the same, where its capability says that it is retired."""
    found = [(name, writer.shop.readable(name)) for name in names]
    return ", ".join("%s %s" % (writer.link(name, to, at=name),html.escape(to.title) if to.name == name else "")
                     for name, to in found if to).strip()


def standing(writer, requirement):
    """The HTML that says what `requirement` was written in place of, and what was written in its place."""
    history = writer.shop.history
    return ["<p>%s %s</p>" % (said, shown) for said, names in (
        ("In its place:", history.replacing(requirement)), ("It replaced", history.replaced(requirement)))
        if (shown := others(writer, names))]


def origin(writer, items):
    """The HTML of each item of `items` that brought the requirement, with the batch that delivered it."""
    out = []
    for item in items:
        brought = "Brought by %s %s" % (writer.link(item.name, item), html.escape(item.title))
        batches = [writer.link(batch.name, batch) for batch in writer.shop.history.delivered(item.name)]
        out.append("<p>%s%s</p>" % (brought, ", in " + ", ".join(batches) if batches else ""))
    return out


def scenarios(writer):
    """The HTML of each scenario of the requirement, with a link for each test module that binds it."""
    page, lay = writer.page, writer.shop.layout
    page.told["scenarios"] = []
    capability, _, ident = page.artifact.name.partition("#")
    path = lay.feature(capability)
    try:
        feature = Feature(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, UnicodeDecodeError, Refused):     # none, or none that reads
        return []
    own = [scenario for scenario in feature.scenarios if ident in scenario.tags]
    bound = features_bindings.binding_modules(lay.features, lay.tests, path, feature) if own else {}
    out = []
    for scenario in own:
        text = textwrap.dedent("\n".join(feature.lines[scenario.start:feature.block(scenario)]))
        page.told["scenarios"].append(text)
        modules = []
        for name in map(lay.relative, bound.get(scenario.title, [])):
            found = writer.shop.readable(name)       # a file git does not hold has no page
            modules.append(writer.link(name, found) if found else html.escape(name))
        out.append("<pre>%s</pre>\n<p>%s</p>" % (
            html.escape(text), "Run by %s" % ", ".join(modules) if modules else "No test runs it."))
    return ['<section class="scenario">\n<h2>Its scenario%s</h2>\n%s\n</section>' % (
        "s" * (len(out) > 1), "\n".join(out))] if out else []


def below(writer, name):
    """The HTML, in parts, of what stands below the text of the artifact opened as `name`: of a requirement all of it; of
    the capability that opens for a retired requirement whose words are lost, what is in that one's place."""
    artifact = writer.page.artifact
    if artifact.kind == "requirement":
        items = writer.shop.history.brought(artifact.name)
        came = standing(writer, artifact.name) + origin(writer, items)
        return (['<section class="origin">\n%s\n</section>' % "\n".join(came)] if came else []) + scenarios(writer) + [
            spec_page_code.changed(writer, items, "its item's")]
    asked = NAMED.fullmatch(" ".join(name.split())) if artifact.kind == "capability" else None
    if not asked:
        return []
    requirement = "%s#%s" % asked.groups()
    return ["<section>\n<p>%s is retired.</p>\n%s\n</section>" % (
        html.escape(requirement), "\n".join(standing(writer, requirement)))]
