"""A model line that gives values to an attribute the element declares typed or bare (r80, i1772, review finding f1):
the element's item of that name is replaced by the item's valued one in place, so the object keeps one line of it."""
import backlog_model


def test_a_typed_attribute_given_values_in_place():
    body = ["object note", "  attributes: title (text), priority (text)", ""]
    laid = backlog_model.merged(body, ["object note", "  attributes: priority: low | high"])
    assert laid == ["object note", "  attributes: title (text), priority: low | high", ""]


def test_a_bare_attribute_given_values_in_place():
    body = ["object note", "  attributes: priority, title (text)", ""]
    laid = backlog_model.merged(body, ["object note", "  attributes: priority: low | high"])
    assert laid == ["object note", "  attributes: priority: low | high, title (text)", ""]


def test_bare_names_before_a_typed_attribute_given_values_keep_its_type():
    body = ["object note", "  attributes: size, priority (number)", ""]
    laid = backlog_model.merged(body, ["object note", "  attributes: priority: low | high"])
    assert laid == ["object note", "  attributes: size (number), priority: low | high", ""]


def test_a_valued_attribute_still_merges_its_values():
    body = ["object note", "  attributes: priority: low | high", ""]
    laid = backlog_model.merged(body, ["object note", "  attributes: priority: urgent"])
    assert laid == ["object note", "  attributes: priority: urgent | low | high", ""]
