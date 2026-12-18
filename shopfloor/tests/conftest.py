"""The suite's commands run as `shop` runs them (b631): the old command names print a notice on stderr that `shop`
replaces them (adapter_cli_respond's `notice`), and the tests that read stderr allow it by running every command with the mark `shop`
sets, until the scenarios and the CLI adapter contract say `shop` (b633). tests/scripts/test_old_names.py clears the
mark to see the notice.

The longest tests run first (i1735): xdist gives the tests out in the order they are collected, so a 25 s test of a
file late in the alphabet would start when the others are nearly done, and the run would wait for it alone."""
import os

os.environ["SHOPSYSTEM_BY_SHOP"] = "1"

# (a file of tests/scripts, the test), the longest first, then one test of each batch template (batch_templates), so
# that the template is built while the others run rather than with every worker waiting on it. A test of it that is
# gone fails test_ceiling's test of this list.
FIRST = (
    ("test_tutorial_steps.py", "test_each_step_s_check_fails_before_its_section_is_walked_and_passes_after"),
    ("test_docs_tutorial.py", "test_the_tutorial_builds_the_notes_example_from_an_empty_folder"),
    ("test_spec_migrated.py", "test_every_live_line_reads_and_uses_only_the_model"),
    ("test_spec_parse_footprint.py", "test_every_parse_read_by_its_footprint_over_a_history_is_a_fresh_parse"),
    ("test_features_generate.py", "test_byte_stable"),
    ("test_decision_checks.py", "test_the_features_are_what_features_generate_writes"),
    ("test_bound.py", "test_every_scenario_has_exactly_one_test"),
    ("test_tools_codified_smoke.py", "test_features_reads_the_generated_features"),
    ("test_bound.py", "test_every_step_of_a_generated_feature_has_one_handler"),
    ("test_decision_checks.py", "test_the_live_decisions_keep_their_tiers"),
    ("test_vocab_audit_elsewhere.py", "test_the_audit_runs_on_a_context_folder_elsewhere"),
    ("test_measure_batch.py", "test_a_merged_batch_is_measured"),
    ("test_batch_fix_loop.py", "test_review_prints_the_next_step"),
    ("test_batch_reviewed.py", "test_status_shows_the_reviews"),
    ("test_batch_review.py", "test_review_leaves_the_checkout_alone"),
)


def pytest_collection_modifyitems(items):
    """The tests of `FIRST` before the others, in its order; the others in the order they were collected."""
    place = {named: k for k, named in enumerate(FIRST)}
    items.sort(key=lambda item: place.get((item.path.name, getattr(item, "originalname", None) or item.name),
                                          len(FIRST)))
