"""What an artifact's page gives under its title (capability pages): a requirement's capability, a link (i1557), and an
item's benefit, one sentence of what it gives the person, which the page's content also gives as `benefit` (pages r74,
i1621); and the title a link for an item gives, its plain title where it has one, else its title (pages r72, r73)."""
import html


def under_title(writer):
    """The HTML lines of the page's header below its title."""
    artifact, out = writer.page.artifact, []
    if artifact.capability:
        out.append("<p>%s the capability %s</p>" % (
            "Retired from" if artifact.fields.get("progress") == "retired" else "In",
            writer.link(artifact.capability, writer.shop.find(artifact.capability))))
    benefit = artifact.fields.get("benefit") if artifact.kind == "item" else None
    if benefit:
        writer.page.told["benefit"] = benefit
        out.append('<p class="benefit">%s</p>' % html.escape(benefit))
    return out


def titled(artifact):
    """{"title": what a link for `artifact` gives it by} of an item; nothing of another kind, whose link gives its
    mention alone."""
    return {"title": artifact.shown} if artifact.kind == "item" else {}
