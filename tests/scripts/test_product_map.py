"""product_map: a bounded context that addresses no subdomain is refused naming it, after its id's form and the cover
of the product's id and before anything of its subdomains, and the refusal of an id outside the product names the
declared id (b681, product r102, r78); while the product has no id it is refused before all that, naming the product
file (b978, r87), and so is a subdomain (b842, r88); product_drop's refusal of a context's only subdomain says what serves it."""
import product_drop
import product_map
import product_store
import pytest
from plumbing.shop_refused import Refused

CONTEXT = "bounded-context/example.org/notes"


def _product():
    subdomains = {"note-taking": {"type": "core", "serves": []}}
    return {**product_store.empty(), "id": "example.org", "purpose": "a product", "subdomains": subdomains}


@pytest.mark.parametrize("ident,reason,names", [
    ("example.org/notes", "id not in the context id form", ["parameter:id"]),
    ("bounded-context/other.org/notes", "id outside the product", ["parameter:id"]),
    (CONTEXT, "bounded context with no subdomain", ["bounded context:" + CONTEXT, "parameter:subdomain"])])
def test_a_context_with_no_subdomain_is_refused_after_its_ids_form_and_cover(ident, reason, names):
    with pytest.raises(Refused) as refused:
        product_map.declare_context(_product(), ident, [], None)
    assert (refused.value.reason, refused.value.names) == (reason, names)
    assert ident in str(refused.value)


@pytest.mark.parametrize("ident,subdomains", [(CONTEXT, ["note-taking"]), ("example.org/notes", []), (CONTEXT, [])])
def test_a_context_is_refused_naming_the_product_file_while_the_product_has_no_id(ident, subdomains):
    with pytest.raises(Refused) as refused:
        product_map.declare_context({**_product(), "id": None}, ident, subdomains, None)
    assert (refused.value.reason, refused.value.names) == ("product with no id", ["file:" + product_store.REL])


@pytest.mark.parametrize("ident,kind", [("note-taking", "core"), ("Note_Taking", "core"), ("note-taking", "central")])
def test_a_subdomain_is_refused_naming_the_product_file_while_the_product_has_no_id(ident, kind):
    with pytest.raises(Refused) as refused:
        product_map.declare_subdomain({**_product(), "id": None}, ident, kind, [])
    assert (refused.value.reason, refused.value.names) == ("product with no id", ["file:" + product_store.REL])


def test_a_context_declared_again_with_no_subdomain_is_refused():
    product = product_map.declare_context(_product(), CONTEXT, ["note-taking"], None)
    with pytest.raises(Refused):
        product_map.declare_context(product, CONTEXT, [], None)


def test_the_drop_of_a_contexts_only_subdomain_says_to_give_it_another_or_drop_it():
    product = product_map.declare_context(_product(), CONTEXT, ["note-taking"], None)
    with pytest.raises(Refused) as refused:
        product_drop.drop_subdomain(product, "note-taking")
    said = str(refused.value)
    assert CONTEXT in said and "with another subdomain" in said and "or drop it" in said
