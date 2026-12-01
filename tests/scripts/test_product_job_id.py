"""product_layer: a job whose id is not of the job id form is refused naming the id, before anything else of the
declaration (b842, product r89); one kept already under another id is still read, assigned and dropped."""
import product_assign
import product_drop
import product_layer
import product_store
import pytest
from plumbing.shop_refused import Refused

WRITER = "the writer"
STATEMENT = "When a thought comes up, the writer wants to note it down, so they can find it later."
CONTEXT = "bounded-context/example.org/notes"


def _product(jobs=()):
    return {**product_store.empty(), "id": "example.org", "purpose": "a product", "actors": [WRITER],
            "jobs": {j: {"actors": [WRITER], "statement": STATEMENT, "needs": []} for j in jobs},
            "contexts": {CONTEXT: {"addresses": []}}}


@pytest.mark.parametrize("ident", ["Take_Repair", "keep_notes", "Keep-notes", "keep--notes", "-keep", "keep-", "",
                                   "keep notes", "job/example.org/keep-notes"])
@pytest.mark.parametrize("actors", [[WRITER], []])
def test_an_id_out_of_the_job_id_form_is_refused_first(ident, actors):
    with pytest.raises(Refused) as refused:
        product_layer.declare_job(_product(), ident, actors, STATEMENT, [])
    assert (refused.value.reason, refused.value.names) == ("id not in the job id form", ["parameter:id"])
    assert ident in str(refused.value)


@pytest.mark.parametrize("ident", ["keep-notes", "j1", "keep"])
def test_an_id_of_the_job_id_form_is_declared(ident):
    assert ident in product_layer.declare_job(_product(), ident, [WRITER], STATEMENT, [])["jobs"]


def test_a_job_kept_under_another_id_is_read_assigned_needed_and_dropped(tmp_path):
    path = tmp_path / product_store.REL
    path.parent.mkdir(parents=True)
    path.write_text(product_store.render(_product(["Take_Repair"])))
    product = product_store.read(tmp_path)
    assert product_assign.assign(product, "Take_Repair", CONTEXT)["contexts"][CONTEXT]["jobs"] == ["Take_Repair"]
    assert product_layer.declare_job(product, "keep", [WRITER], STATEMENT, ["Take_Repair"])["jobs"]["keep"]
    assert product_drop.drop_job(product, "Take_Repair")["jobs"] == {}
    with pytest.raises(Refused):
        product_layer.declare_job(product, "Take_Repair", [WRITER], STATEMENT, [])
