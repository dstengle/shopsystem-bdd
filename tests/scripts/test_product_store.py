"""product_store: what `render` writes reads back, a purpose, a job statement and a detail's key of a character outside
the Basic Multilingual Plane among them, and a text that would not read back is refused, the file unchanged and nothing
committed (b678)."""
import subprocess

import product_store
import pytest
from plumbing.shop_refused import Refused

SMILE = "\U0001F600"


def _git(repo, *args):
    return subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True).stdout


def _repo(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(tmp_path, "init", "-q", "-b", "main", str(repo))
    _git(repo, "config", "user.name", "t")
    _git(repo, "config", "user.email", "t@example.org")
    return repo


def test_a_purpose_a_job_statement_and_a_detail_outside_the_bmp_read_back(tmp_path):
    repo = _repo(tmp_path)
    job = {"actors": ["the cook"], "statement": "When hungry, the cook wants %s, so they can eat." % SMILE, "needs": []}
    product = {**product_store.empty(), "id": "example.org", "purpose": "Cooking %s." % SMILE, "actors": ["the cook"],
               "jobs": {"cook-%s" % SMILE: job}, "detail %s" % SMILE: {"key %s" % SMILE: [SMILE, {SMILE: 1}]}}
    assert product_store.kept(repo, product, "fixture")
    assert product_store.read(repo) == product


def test_a_product_that_would_not_read_back_is_refused_unchanged(tmp_path):
    repo = _repo(tmp_path)
    product = {**product_store.empty(), "id": "example.org", "purpose": "A purpose."}
    product_store.kept(repo, product, "fixture")
    before, head = (repo / product_store.REL).read_text(), _git(repo, "rev-parse", "HEAD")
    with pytest.raises(Refused) as refused:      # a lone surrogate is no character TOML can hold
        product_store.kept(repo, {**product, "purpose": "\udcff"}, "broken")
    assert product_store.REL in str(refused.value)
    assert (repo / product_store.REL).read_text() == before
    assert _git(repo, "rev-parse", "HEAD") == head
