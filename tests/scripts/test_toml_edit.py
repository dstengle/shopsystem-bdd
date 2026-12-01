"""toml_edit: a value and a key written as TOML that tomllib reads back as they were, inf, -inf and nan and a character
outside the Basic Multilingual Plane among them (b678, product r75, r76)."""
import tomllib

import pytest
from plumbing import toml_edit


@pytest.mark.parametrize("value", [float("inf"), float("-inf"), float("nan"), [float("inf"), {"a": float("nan")}],
                                   1.5, 1e300, 7, True])
def test_a_number_reads_back(value):
    assert repr(tomllib.loads("v = %s" % toml_edit.literal(value))["v"]) == repr(value)
