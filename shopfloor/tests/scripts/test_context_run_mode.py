"""The design of a transaction by its context run, whatever its mode (context-runs r47-r49, i1716, i1720): an involved
transaction and a delegated one alike are designed by the designers, the person told of the design-decision, or
asked about it where it names an external dependency the bounded context does not hold."""
import context_run
import context_runs


class Stand:
    """Every port of the run, each request it is asked kept in `asked`."""

    def __init__(self, unheld=()):
        self.asked, self.not_held = [], list(unheld)

    def answer(self, root, ident, status):
        self.asked.append("answer")
        return {"id": ident, "status": status}

    def design(self, root, transaction):
        self.asked.append("design")
        return "0001"

    def unheld(self, root, transaction, decision):
        return list(self.not_held)

    def ask(self, root, transaction, decision, unheld):
        self.asked.append("ask")
        return "0002"

    def tell(self, root, transaction, decision):
        self.asked.append("tell")

    def find(self, root, transaction, decision):
        self.asked.append("find %s" % decision)
        return []

    def shape(self, root, transaction, decision):
        return ["b1"]

    def open(self, root):
        return "1"

    def run(self, root, batch):
        return None

    def serving(self, root, ident):
        return []

    def resolution(self, root, ident):
        return "r47"

    def deliver(self, root, ident, resolution):
        return {"id": ident, "status": "delivered"}


def ran(tmp_path, mode, unheld=()):
    stand = Stand(unheld)
    ports = context_run.Ports(transactions=stand, designers=stand, shapers=stand, batches=stand, backlog=stand,
                              context=stand, measurement=stand, questions=stand, pause=lambda: None)
    context_run.receive(tmp_path, "t1", ports, said=lambda _text: None, mode=mode)
    return stand.asked


def test_an_involved_transaction_is_designed_and_the_person_told(tmp_path):
    assert ran(tmp_path, context_runs.INVOLVED)[:4] == ["answer", "design", "tell", "find 0001"]


def test_a_delegated_transaction_is_designed_and_the_person_told(tmp_path):
    assert ran(tmp_path, context_runs.DELEGATED)[:4] == ["answer", "design", "tell", "find 0001"]


def test_a_design_naming_an_unheld_dependency_is_asked_in_a_delegated_run_too(tmp_path):
    assert ran(tmp_path, context_runs.DELEGATED, ["requests"])[:4] == ["answer", "design", "ask", "find 0002"]
