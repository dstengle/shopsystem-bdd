"""model_adapter's `unformed` (b621): each contract an adapter spec holds for a provider of its `providers:` is read by
the contract form, whatever keeps it from conforming; the scenario of checking r182 drives the one out of the form."""
import adapter_provider
import contract_form
import model_adapter
import pytest

PROVIDER = "bounded-context/example.org/fixture/inventory"
GOOD = 'context = "%s"\nversion = "%%s"\nterms = ["product (noun): A thing."]\n' % PROVIDER
UNFORMED = {"no TOML": b"context = ", "no UTF-8": b'context = "\xff"\nversion = "1.2.0"\n',
            "terms no list": b'context = "c"\nversion = "1.2.0"\nterms = 3\n',
            "objects no table": b'context = "c"\nversion = "1.2.0"\nobjects = "o"\n',
            "an operation no table": b'context = "c"\nversion = "1.2.0"\n[operations]\n"inventory.hold" = 1\n'}


def held(root, version, text):
    path = root / "provider" / "example.org" / "fixture" / "inventory" / version / "contract.toml"
    path.parent.mkdir(parents=True)
    path.write_bytes(text)
    return path.relative_to(root).as_posix()


def index(root, *providers):
    (root / "spec").mkdir()
    (root / "spec" / "index.md").write_text("---\nkind: adapter\nproviders: [%s]\n---\n" % ", ".join(providers))


@pytest.mark.parametrize("text", UNFORMED.values(), ids=UNFORMED)
def test_a_contract_out_of_the_form_is_named_and_crashes_no_reader(tmp_path, text):
    where = held(tmp_path, "1.2.0", text)
    index(tmp_path, PROVIDER)
    found = model_adapter.unformed(tmp_path, [PROVIDER])
    assert found and all(p.startswith(where + ": ") for p in found)
    (_, provider, contract), = adapter_provider.contracts(tmp_path)
    assert provider == PROVIDER and contract.get("terms", []) == [] and contract.get("operations", {}) == {}


def test_a_contract_that_conforms_is_no_problem_and_is_read_whole(tmp_path):
    held(tmp_path, "1.2.0", (GOOD % "1.2.0").encode())
    assert model_adapter.unformed(tmp_path, [PROVIDER, PROVIDER + "@1.2.0"]) == []
    assert contract_form.readable(GOOD % "1.2.0")["terms"] == ["product (noun): A thing."]


def test_the_version_a_provider_pins_is_the_one_read_and_any_when_it_pins_none(tmp_path):
    held(tmp_path, "1.2.0", (GOOD % "1.2.0").encode())
    bad = held(tmp_path, "1.3.0", (GOOD % "1.3.0" + 'bogus = "b"\n').encode())
    assert model_adapter.unformed(tmp_path, [PROVIDER + "@1.2.0"]) == []
    assert model_adapter.unformed(tmp_path, [PROVIDER]) == [bad + ": the contract: bogus is no key of the contract form"]
    assert len(model_adapter.unformed(tmp_path, [PROVIDER, PROVIDER + "@1.3.0"])) == 1


def test_a_contract_of_no_provider_named_or_at_no_version_is_not_read(tmp_path):
    held(tmp_path, "1.2.0", b"bogus")
    assert model_adapter.unformed(tmp_path, []) == []
    assert model_adapter.unformed(tmp_path, [PROVIDER + "@1.*"]) == []
