"""The delivery settings form's price of a model (b980): a finite number of 0 or more, in `work settings set` and in
`problems` alike."""
import backlog_testing  # noqa: F401  (the scripts directory on the path)
import delivery_settings
import pytest
from plumbing.shop_files import Refused

PRICES = "{ input = %s, output = 1.0, cache_read = 1.0 }"
NOT_FINITE = ("inf", "+inf", "-inf", "nan")


@pytest.mark.parametrize("number", NOT_FINITE)
def test_set_refuses_a_price_that_is_not_finite_and_writes_nothing(tmp_path, monkeypatch, number):
    monkeypatch.setattr(delivery_settings.shop_files, "committed", lambda *given: given[-1]())
    text = PRICES % number
    with pytest.raises(Refused) as refused:
        delivery_settings.set_setting(tmp_path, "prices.x", text)
    assert refused.value.names == ["setting value:%s" % text]
    assert "finite numbers of 0 or more" in str(refused.value)
    assert not (tmp_path / delivery_settings.rel(tmp_path)).exists()


@pytest.mark.parametrize("number", NOT_FINITE)
def test_problems_names_a_price_that_is_not_finite(number):
    assert delivery_settings.problems("[prices]\nx = %s\n" % (PRICES % number)) == ["prices.x"]


@pytest.mark.parametrize("number", ("0", "0.0", "1.5", "1" + "0" * 400))
def test_a_finite_price_of_0_or_more_is_of_the_form(number):
    assert delivery_settings.problems("[prices]\nx = %s\n" % (PRICES % number)) == []
