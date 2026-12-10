"""batch_rerun's failure of a test (batches r367, i1407): the last lines a run printed of it, its section in pytest's
failures report, assertion and end of traceback, a class's test by its method's name, else its short summary line,
and the names and text a breaking finish's refusal gives of each."""
import batch_rerun

OUTPUT = """FF                                                                       [100%]
=================================== FAILURES ===================================
___________________________________ test_one ___________________________________

    def test_one():
>       assert 1 == 2, "boom"
E       AssertionError: boom

a.py:2: AssertionError
_______________________________ TestK.test_three _______________________________

    def test_three(self):
>       raise ValueError("bad")
E       ValueError: bad

a.py:6: ValueError
=========================== short test summary info ============================
FAILED a.py::test_one - AssertionError: boom
FAILED a.py::TestK::test_three - ValueError: bad
FAILED a.py::test_gone - broken
2 failed in 0.10s
"""


def test_a_failure_is_its_report_section_s_last_lines():
    assert batch_rerun.failure(OUTPUT, "a.py::test_one") == (
        '    def test_one():\n>       assert 1 == 2, "boom"\nE       AssertionError: boom\na.py:2: AssertionError')
    found = batch_rerun.failure(OUTPUT, "a.py::TestK::test_three")
    assert found.endswith("E       ValueError: bad\na.py:6: ValueError")


def test_a_failure_with_no_section_is_its_summary_line_else_nothing():
    assert batch_rerun.failure(OUTPUT, "a.py::test_gone") == "FAILED a.py::test_gone - broken"
    assert batch_rerun.failure(OUTPUT, "a.py::test_other") == ""


def test_a_failure_keeps_its_last_lines_alone():
    section = "_____ test_long _____\n" + "".join("line %d\n" % n for n in range(40)) + "=== end ===\n"
    found = batch_rerun.failure(section, "a.py::test_long").splitlines()
    assert len(found) == batch_rerun.LAST and found[-1] == "line 39"


def test_a_breaking_run_names_each_scenario_then_each_failure():
    assert batch_rerun.named(OUTPUT, ["a.py::test_gone"]) == [
        "scenario:a.py::test_gone", "failure:FAILED a.py::test_gone - broken"]
    assert batch_rerun.said(OUTPUT, ["a.py::test_gone"]) == (
        "\n\nfailure of a.py::test_gone:\nFAILED a.py::test_gone - broken")
