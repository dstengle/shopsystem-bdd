"""product_drop: a drop of a job, a product actor, a subdomain or a bounded context the product does not hold
is refused naming it, the product file unchanged and nothing committed (b812, product r64-r67; it completed unchanged
before, b795's review f1). One still referred to is refused naming everything that refers to it at once, each with what
to do of it (b842, r92-r95)."""
import argparse
import subprocess

import product_drop
import product_drop_cli
import product_store
import pytest
from plumbing.shop_refused import Refused


def _git(repo, *args):
    return subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True).stdout


def _repo(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(tmp_path, "init", "-q", "-b", "main", str(repo))
    _git(repo, "config", "user.name", "t")
    _git(repo, "config", "user.email", "t@example.org")
    product = {**product_store.empty(), "id": "example.org", "purpose": "a product", "actors": ["the developer"]}
    product_store.kept(repo, product, "fixture")
    return repo


@pytest.mark.parametrize("what,dest", [("job", "job"), ("actor", "product_actor"), ("subdomain", "subdomain"),
                                       ("context", "bounded_context")])
def test_a_drop_of_what_the_product_does_not_hold_is_refused_unchanged(tmp_path, what, dest):
    repo = _repo(tmp_path)
    before, head = (repo / product_store.REL).read_text(), _git(repo, "rev-parse", "HEAD")
    ident = "bounded-context/example.org/unheld" if what == "context" else "unheld"
    args = argparse.Namespace(root=repo, what=what, **{dest: ident})
    with pytest.raises(Refused) as refused:
        product_drop_cli.cmd_drop(args)
    assert refused.value.reason.endswith("outside the product") and ident in str(refused.value)
    assert (repo / product_store.REL).read_text() == before
    assert _git(repo, "rev-parse", "HEAD") == head


def test_a_drop_with_no_product_file_writes_none(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(tmp_path, "init", "-q", "-b", "main", str(repo))
    with pytest.raises(Refused):
        product_drop_cli.cmd_drop(argparse.Namespace(root=repo, what="job", job="unheld"))
    assert not (repo / product_store.REL).exists()


ONE, TWO = "bounded-context/example.org/one", "bounded-context/example.org/two"


def _referred():
    """keep-parts, needed by two jobs, held by a bounded context and served by two subdomains; `the cook` had by the
    three jobs and mapped by both bounded contexts."""
    def job(needs):
        return {"actors": ["the cook"], "statement": "", "needs": needs}
    return {**product_store.empty(), "id": "example.org", "actors": ["the cook"],
            "jobs": {"keep-parts": job([]), "mend": job(["keep-parts"]), "sell": job(["keep-parts"])},
            "subdomains": {"stock": {"type": "core", "serves": ["keep-parts"]},
                           "repair": {"type": "core", "serves": ["keep-parts", "mend"]}},
            "contexts": {ONE: {"addresses": ["stock", "repair"], "jobs": ["keep-parts", "mend"],
                               "actors": {"the cook": "the person"}},
                         TWO: {"addresses": ["stock"], "actors": {"the cook": "the person"}}}}


@pytest.mark.parametrize("drop,it,names,todo", [
    (product_drop.drop_job, "keep-parts",
     ["job:mend", "job:sell", "bounded context:" + ONE, "subdomain:stock", "subdomain:repair"],
     ["drop it first, or declare it again without the need"] * 2 + ["unassign it first"]
     + ["declare it again without the job first"] * 2),
    (product_drop.drop_actor, "the cook",
     ["job:keep-parts", "job:mend", "job:sell", "bounded context:" + ONE, "bounded context:" + TWO],
     ["declare it again without it, or drop it first"] * 3 + ["drop it first, its jobs unassigned"] * 2),
    (product_drop.drop_subdomain, "stock", ["bounded context:" + ONE, "bounded context:" + TWO],
     ["or drop it first"] * 2),
    (product_drop.drop_context, ONE, ["job:keep-parts", "job:mend"], ["unassign it first"] * 2)])
def test_a_drop_refused_names_everything_that_refers_to_it_and_what_to_do_of_each(drop, it, names, todo):
    with pytest.raises(Refused) as refused:
        drop(_referred(), it)
    said = str(refused.value).split("; ")
    assert refused.value.names == names and refused.value.reason
    assert len(said) == len(names)
    for part, name, what in zip(said, names, todo, strict=True):
        assert name.split(":", 1)[1] in part and what in part, part
