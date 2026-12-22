"""domain_model_aggregates: the aggregates and the use cases of a model block read (i1598), a line of neither form
refused naming the file and the line."""
import domain_model_parse
import pytest
from domain_model_aggregates import Aggregate, UseCase
from plumbing.shop_refused import Refused


def _read(block):
    return domain_model_parse.Reader("a.md", "notes").read(block.splitlines(), 1)


def test_an_aggregate_holds_each_part_of_its_holds_lines_once():
    read = _read("aggregate product\n  holds: product actor; job\n  holds: job;\n    subdomain\nobject job\n")
    assert read.aggregates == [Aggregate("product", "notes", "a.md:1", ["product actor", "job", "subdomain"])]
    assert [o.name for o in read.objects] == ["job"]


def test_a_use_case_adds_removes_or_reads_one_element():
    read = _read("use case product.drop job: removes job\nuse case product.add: adds product actor\n"
                 "use case product.read: reads product\n")
    assert read.use_cases == [UseCase("product.drop job", "removes", "job", "notes", "a.md:1"),
                              UseCase("product.add", "adds", "product actor", "notes", "a.md:2"),
                              UseCase("product.read", "reads", "product", "notes", "a.md:3")]


@pytest.mark.parametrize("block, said", [
    ("aggregate product\n  relations: holds → job (many)\n", "a.md:2: an aggregate's member is"),
    ("aggregate product\n  holds:\n", "a.md:2: an aggregate's member is"),
    ("use case drop: removes job\n", "a.md:1: a use case is"),
    ("use case product.drop: changes job\n", "a.md:1: a use case is"),
    ("use case product.drop: removes job\n  holds: job\n", "a.md:2: not a member of any element"),
    ("aggregate\n", "a.md:1: not an object")])
def test_a_line_of_neither_form_is_refused_naming_its_line(block, said):
    with pytest.raises(Refused, match=said):
        _read(block)
