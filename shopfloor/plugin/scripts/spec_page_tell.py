"""What `--json` gives of an artifact whose page the front end draws (capability pages, i1846; spec_page_app's `KINDS`):
`tell(writer)` notes in the page of `writer` (spec_page_html) each link its fields and its text give, and in its `told`
what is said besides: an item's benefit (spec_page_header) and notes (spec_page_notes), an epic's items (spec_page_epic),
and a batch's stage, items and questions (spec_page_batch). It gives no HTML."""
import spec_page_batch
import spec_page_code
import spec_page_epic
import spec_page_header
import spec_page_html as H
import spec_page_notes


def tell(writer):
    artifact = writer.page.artifact
    head, body, _, holds = H.parts(artifact)
    writer.inline(artifact.title)
    spec_page_header.under_title(writer)
    writer.fields(head)
    if artifact.kind == "epic":
        spec_page_epic.tell(writer)
    if artifact.kind == "batch":
        spec_page_batch.tell(writer, body)
    spec_page_notes.read(writer, body, holds)
    if artifact.kind == "item":
        spec_page_code.changed(writer, [artifact], "its")
