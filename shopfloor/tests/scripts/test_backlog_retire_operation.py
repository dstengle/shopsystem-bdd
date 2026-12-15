"""One operation of a service retired (i1638): its model line `operation <service>.<operation>` read, and its span in
a model's lines, its continuation lines with it and a blank line after it left."""
import backlog_retire_operation as op

BODY = ["service notes", "  operation add(text)  outcomes: done", "  operation file(note)",
        "    outcomes: done | refused: not a draft note", "", "  operation list()  outcomes: returned",
        "", "object tag", "  attributes: name (text)"]


def test_the_model_line_names_a_service_and_an_operation():
    assert op.named("operation notes.file") == ("notes", "file")
    assert op.named("operation  work queue.retire model line") == ("work queue", "retire model line")
    assert op.named("object tag") is None and op.named("operation notes") is None


def test_the_span_holds_the_operation_and_its_continuation_lines():
    assert op.span(BODY, "operation notes.file") == (2, 4)
    assert op.span(BODY, "operation notes.add") == (1, 2)
    assert op.span(BODY, "operation notes.list") == (5, 6)


def test_an_operation_the_service_does_not_declare_has_no_span():
    assert op.span(BODY, "operation notes.forget") is None
    assert op.span(BODY, "operation tags.file") is None
