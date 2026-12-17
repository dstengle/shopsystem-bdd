"""The step bindings of features/questions.feature: a node asks or withdraws a question with the questions program
and a participant writes with the conversations program, as spec/adapters/cli.toml says, the node's run named in
its environment; the watcher resumes a run and a node waits on a question by asking the runs service in-process; the
person opens a conversation in the mail client driven with Textual's pilot. A Then reads the program's exit and
output, what the runs service returned and what was kept: the questions, a file each, their runs and conversations.
The world is questions_world's."""
from datetime import datetime, timedelta, timezone

from pytest_bdd import given, parsers, scenarios, then, when

from mail_client_world import world  # noqa: F401  (world: qw's fixture)
from questions_world import PARTICIPANT, RUN, all_answers, answered, kept_world, program, questions, qw  # noqa: F401
from questions_world import runs, store
from transactions_world import shown

scenarios("questions.feature")


@given(parsers.re(r"a node (?P<n>\w+)$"))
def a_node(qw, n):
    pass


@given(parsers.re(r"a run (?P<r>\w+)$"))
def a_run(qw, r):
    qw["runs"][r] = None


@given(parsers.parse("the run {r} has the node {n}"))
def run_has_node(qw, r, n):
    qw["nodes"][r] = n


@given(parsers.parse("the status of the run {r} is `running`"))
def run_running(qw, r):
    qw["named"].setdefault("running", set()).add(r)


@given(parsers.re(r"a question (?P<q>\w+)$"))
def a_question(qw, q):
    qw["questions"][q] = "Which branch does the work of %s go on?" % q


@given(parsers.parse("the status of the question {q} is `{value}`"))
def question_status(qw, q, value):
    qw["qstatus"][q] = value


@given(parsers.re(r"a conversation (?P<c>\w+)$"))
def a_conversation(qw, c):
    qw["conversations"].append(c)


@given(parsers.parse("the conversation {c} holds the question {q}"))
def holds_question(qw, c, q):
    qw["in"][q] = c


@given(parsers.re(r"a mail client (?P<m>\w+)$"))
def a_mail_client(qw, m):
    pass


@given(parsers.re(r"a participant (?P<p>\w+)$"))
def a_participant(qw, p):
    qw["participants"][p] = "participant-" + p


@given(parsers.re(r"a message (?P<m>\w+)$"))
def a_message(qw, m):
    qw["messages"][m] = "The text of " + m


@given(parsers.parse("the run {r} is on the conversation {c}"))
def run_on(qw, r, c):
    qw["on"][r] = c


@given(parsers.parse("the run {r} holds the question {q}"))
def run_holds(qw, r, q):
    qw["holds"][q] = r


@given(parsers.re(r"a run state (?P<s>\w+)$"))
def a_run_state(qw, s):
    pass


@given(parsers.parse("the run {r} has the run state {s}"))
def has_run_state(qw, r, s):
    qw["states"][r] = s


@given(parsers.re(r"an answer (?P<a>\w+)$"))
def an_answer(qw, a):
    qw["answers"][a] = "The answer " + a


@given(parsers.parse("the answer {a} is to the question {q}"))
def answer_to(qw, a, q):
    qw["to"][a] = q


@given(parsers.parse("the answer {a} is not to the question {q}"))
def answer_not_to(qw, a, q):
    qw["not_to"][a] = q


@when(parsers.parse("the node {n} asks the question {q} in the conversation {c}"))
def node_asks(qw, n, q, c):
    asked = qw["questions"].pop(q)
    kept_world(qw)
    r = next(r for r, node in qw["nodes"].items() if node == n)
    program(qw, "questions", "ask", "--conversation", qw["ids"][c], "--question", asked, env={RUN: str(qw["runs"][r])})
    assert qw["run"].returncode == 0, qw["run"].stderr
    qw["qids"][q] = qw["run"].stdout.split()[0]
    assert asked in qw["run"].stdout


@when(parsers.parse("the person opens the conversation {c} in the mail client {m}"))
def person_opens(qw, c, m):
    kept_world(qw)
    view = {"dir": qw["dir"], "conversations": {c: qw["ids"][c]}, "screen": None}
    shown(view, c)
    qw["screen"] = view["screen"]


@when(parsers.parse("the participant {p} writes the message {m} in the conversation {c}"))
def participant_writes(qw, p, m, c):
    kept_world(qw)
    qw["before"] = datetime.now(timezone.utc).replace(microsecond=0)
    program(qw, "conversations", "write", "--conversation", qw["ids"][c], "--message", qw["messages"][m],
            env={PARTICIPANT: qw["participants"][p]})
    assert qw["run"].returncode == 0, qw["run"].stderr


@when(parsers.parse("the watcher resumes the run {r}"))
def watcher_resumes(qw, r):
    kept_world(qw)
    qw["resumed"] = runs().resume(qw["runs"][r])
    qw["returned"] = qw["resumed"].answers


@when(parsers.parse("the node {n} withdraws the question {q}"))
def node_withdraws(qw, n, q):
    kept_world(qw)
    program(qw, "questions", "withdraw", "--question", qw["qids"][q])
    assert qw["run"].returncode == 0, qw["run"].stderr


@when(parsers.parse("the node {n} waits on the question {q}"))
def node_waits(qw, n, q):
    kept_world(qw)
    qw["returned"] = runs().wait(qw["dir"], qw["qids"][q])


@then(parsers.parse("the conversation {c} holds the question {q}"))
def conversation_holds(qw, c, q):
    assert qw["qids"][q] in questions().of_conversation(qw["dir"], qw["ids"][c])


@then(parsers.parse("the questions service keeps the question {q}"))
def keeps_question(qw, q):
    assert questions().text(qw["dir"], qw["qids"][q]) in qw["run"].stdout


@then(parsers.parse("the run {r} holds the question {q}"))
def run_holds_question(qw, r, q):
    assert qw["qids"][q] in questions().held(qw["runs"][r])


@then(parsers.re(r"the (?P<service>questions|conversations) service sets the status of the question (?P<q>\w+) "
                 r"to `(?P<value>[\w-]+)`"))
def sets_question_status(qw, service, q, value):
    assert questions().status(qw["dir"], qw["qids"][q]) == value


@then(parsers.re(r"the (?P<service>questions|conversations) service sets the state of the conversation (?P<c>\w+) "
                 r"to `(?P<value>[\w-]+)`"))
def sets_conversation_state(qw, service, c, value):
    assert questions().state(qw["dir"], qw["ids"][c]) == value


@then(parsers.parse("the mail client service returns the question {q}"))
def mail_client_returns_question(qw, q):
    assert questions().text(qw["dir"], qw["qids"][q]) in qw["screen"]["state"]


@then(parsers.parse("the mail client service returns the state of the conversation {c}"))
def mail_client_returns_state(qw, c):
    assert questions().state(qw["dir"], qw["ids"][c]) in qw["screen"]["state"].split()


@then(parsers.parse("the conversations service keeps the answer {a}"))
def keeps_answer(qw, a):
    kept_answers = [x for x in all_answers(qw) if x["text"] in qw["messages"].values()]
    assert len(kept_answers) == 1, kept_answers
    qw["named"][a] = kept_answers[0]
    assert kept_answers[0]["text"] in qw["run"].stdout


@then(parsers.parse("the answer {a} is to the question {q}"))
def is_to(qw, a, q):
    assert qw["named"][a] in questions().answers(qw["dir"], qw["qids"][q])


@then(parsers.parse("the answer {a} has the participant {p}"))
def has_participant(qw, a, p):
    assert qw["named"][a]["participant"] == qw["participants"][p]


@then(parsers.parse("the conversations service keeps the date {d}"))
def keeps_date(qw, d):
    qw["named"][d] = date = datetime.fromisoformat(next(x for x in qw["named"].values()
                                                        if isinstance(x, dict) and "date" in x)["date"])
    assert qw["before"] <= date <= datetime.now(timezone.utc) + timedelta(seconds=1)


@then(parsers.parse("the answer {a} has the date {d}"))
def has_date(qw, a, d):
    assert datetime.fromisoformat(qw["named"][a]["date"]) == qw["named"][d]


@then(parsers.parse("the conversations service does not keep the run {r}"))
def keeps_no_run(qw, r):
    c = qw["on"][r]
    assert runs().current(qw["dir"], qw["ids"][c]) is None
    assert not (qw["dir"] / "runs").exists()
    assert "agent" not in [author for author, _ in store().messages(qw["dir"], qw["ids"][c])]     # no turn taken


@then(parsers.parse("the runs service returns the run state {s}"))
def returns_run_state(qw, s):
    assert qw["resumed"].state is qw["named"][s] and qw["resumed"].state


@then(parsers.parse("the runs service returns the answer {a}"))
def returns_answer(qw, a):
    assert answered(qw, a) in qw["returned"]


@then(parsers.parse("the runs service does not return the answer {a}"))
def returns_not_answer(qw, a):
    assert answered(qw, a) in all_answers(qw)
    assert answered(qw, a) not in qw["returned"]
