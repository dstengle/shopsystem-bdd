"""Every requirement a query's operation gives (spec_derive_reads, i1884), run through the command line: one test, named by
the derived requirement, over the things the query's capability keeps a table of (`TABLES`). The adapter contract says the
command, and what comes back is compared whole with what the store holds; a refusal gives nothing and names what is not
there. A query the domain model declares of an element no table has fails.

`READS` are the reads of specification-reading, which the domain model does not declare yet: each is read as if it did, and
is left out here once it does. Three faults planted in the program each fail the test that covers them."""
import dataclasses
import sys

import adapter_cli
import domain_model
import pytest
import shop_run
import spec_derive_reads
import specification_reading_things
from domain_model_aggregates import UseCase
from plumbing import layout, plugin_home
from spec_derive_words import Words, slug

CONTEXT = plugin_home.PLACE
TABLES = (specification_reading_things,)
READS = {"capability": "capability", "module": "module", "terms": "term", "adapter contract": "adapter contract",
         "product": "product", "settings file": "settings file", "index file": "index file"}


def _queries():
    """{element slug: element} read, and every derived requirement of each query by its name."""
    model = domain_model.load(CONTEXT)
    declared = {case.operation for case in model.use_cases}
    cases = model.use_cases + [UseCase("specification.%s" % name, "reads", element) for name, element in
                               (("read " + name, element) for name, element in READS.items())
                               if "specification.%s" % name not in declared]
    found = spec_derive_reads.derive(Words(CONTEXT, dataclasses.replace(model, use_cases=cases)))
    return {slug(c.element): c.element for c in cases if c.change == "reads"}, {d.name: d for d in found}


ELEMENTS, DERIVED = _queries()


def _table(element):
    return next((table for table in TABLES if element in table.THINGS), None)


def _run(root, name, python=None):
    """What the program replies to the request of the derived requirement `name`, checked against the store."""
    derived = DERIVED[name]
    element, basis, _, *source = name.split("/")
    table = _table(ELEMENTS[element])
    assert table, "no table of TABLES has a thing for the element %s that %s reads" % (ELEMENTS[element], derived.operation)
    table.store(root)
    thing, contract = table.THINGS[ELEMENTS[element]], adapter_cli.read(CONTEXT)
    parameters = contract.operations[derived.operation].parameters
    asked = {thing.asked: thing.name} if thing.name else {}
    of = next((p for p in [thing.asked, *parameters] if source == [slug(p)]), None)     # the thing or the part it is of
    missing = None
    if basis == "part":
        asked[of], want = thing.parts[of]
    elif basis == "whole":
        want = thing.text
    elif thing.name:
        missing = asked[of] = thing.absent[of]
    else:
        lay = layout.located(root)
        thing.path(lay).unlink()
        missing = lay.relative(thing.path(lay))
    done = shop_run.run("shop", *adapter_cli.argv(contract, derived.operation, asked, without=parameters), cwd=root,
                        python=python)
    if missing is None:
        assert (done.outcome, done.stdout) == ("returned", want), (derived.text, done.stdout, done.stderr)
    else:
        assert (done.outcome, done.stdout) == ("refused", "") and str(missing) in done.stderr, (
            derived.text, done.stdout, done.stderr)
        assert "usage:" not in done.stderr, done.stderr


@pytest.mark.parametrize("name", DERIVED)
def test_a_query_does_what_its_operation_says(tmp_path, name):
    _run(tmp_path, name)


def test_the_reads_of_specification_reading_give_every_requirement_they_have():
    given = [d.basis for d in DERIVED.values() if d.operation in ["specification.read " + name for name in READS]]
    assert {basis: given.count(basis) for basis in spec_derive_reads.BASES} == {"whole": 7, "part": 4, "absence": 10}


# `shop` execs the program of its command: run here in the one process, so that what is planted stays in it
PLANTED = """import os, runpy, sys
def run(_, argv):
    sys.argv = argv[1:]
    runpy.run_path(sys.argv[0], run_name="__main__")
    sys.exit()
os.execv = run
sys.path.insert(0, sys.argv[1].rpartition("/")[0])
import spec_reading
%s
run(None, sys.argv)
"""
FAULTS = {
    "another thing": ("capability/whole/specification.read-capability",
                      "kept = spec_reading.capability\nspec_reading.capability = lambda root, name: kept(root, 'other')", "Stand"),
    "a part cut short": ("capability/part/specification.read-capability/section",
                         ("kept = spec_reading.section\n"
                         "spec_reading.section = lambda text, name: kept(text, name).rpartition('- ')[0]"), "to do with others"),
    "a refusal that names nothing": ("capability/absence/specification.read-capability/section",
                                     ("from plumbing.shop_refused import Refused\n"
                                     "spec_reading.refused = lambda kind, name, why: Refused('it is not there')"), "it is not there")}


@pytest.mark.parametrize("fault", FAULTS)
def test_a_fault_planted_in_a_read_fails_its_requirement(tmp_path, fault):
    name, plant, replied = FAULTS[fault]
    program = tmp_path / "planted.py"
    program.write_text(PLANTED % plant)
    with pytest.raises(AssertionError, match=replied):
        _run(tmp_path, name, python=[sys.executable, program])
    program.write_text(PLANTED % "")
    _run(tmp_path, name, python=[sys.executable, program])      # the same program with no fault holds
