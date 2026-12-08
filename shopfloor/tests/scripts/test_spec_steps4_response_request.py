"""A response that completes or refuses another request (i1272): the request it answers is brought in by a Given, its
requester its subject ("the driver runs the batch b1"), and the Then says it "the request to run the batch b1"; the
two exit lines of batches.run (r275, r276 on i1266), read against this context's own specification."""
import pytest
import spec_grammar4
import spec_lf
import spec_rgl_steps
import spec_steps4
import toolchain
from plumbing import plugin_home
from spec_lf_core import Ref

CONTEXT = plugin_home.HOME.parent
DRIVER = Ref("x0", "agent", "constant", "the driver")
ASKS = {"batches.run": DRIVER, "batches.abandon": DRIVER, "reviews.conclude": DRIVER}
ABANDONED = ("When the batches service completes the request to abandon a batch, the batches service shall refuse the "
             "request to run the batch.")
CONCLUDED = ("While a review of a batch holds no review finding whose triage is `fix now`, when the reviews service "
             "completes the request to conclude the review, the batches service shall complete the request to run the "
             "batch.")


@pytest.fixture(scope="module", autouse=True)
def tools():
    toolchain.require()


@pytest.fixture(scope="module")
def loaded():
    return spec_rgl_steps.load(CONTEXT)


def steps(loaded, line, asks=ASKS):
    vocab, gram = loaded
    parsed = spec_grammar4.parse(CONTEXT, line)
    assert parsed.tree, parsed.refusal
    form = spec_lf.form(vocab, parsed.tree)
    return [(k, spec_rgl_steps.text(gram, t)) for k, t in spec_steps4.cases(vocab, [("batches#r1", form)],
                                                                           asks=asks)[0]]


def test_a_response_that_refuses_another_request_names_its_requester(loaded):
    assert steps(loaded, ABANDONED) == [
        ("given", "a batch b1"), ("given", "the driver abandons the batch b1"),
        ("given", "the driver runs the batch b1"),
        ("when", "the batches service completes the request to abandon the batch b1"),
        ("then", "the batches service refuses the request to run the batch b1")]


def test_a_response_that_completes_another_request_names_its_requester(loaded):
    said = steps(loaded, CONCLUDED)
    assert ("given", "the driver runs the batch b1") in said
    assert said[-2:] == [("when", "the reviews service completes the request to conclude the review r1"),
                         ("then", "the batches service completes the request to run the batch b1")]


def test_a_request_answered_with_no_requester_is_refused_naming_its_operation(loaded):
    # batches.run is asked by the person (its model line), batches.abandon by no actor the model names
    with pytest.raises(spec_steps4.TraceError, match="batches.abandon"):
        steps(loaded, ABANDONED, {"batches.run": DRIVER})
