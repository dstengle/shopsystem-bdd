"""The mode of a transaction read by its context run (context-runs r46, i1716): only a delegated transaction is designed
by the designers; an involved one makes no designers request."""
import context_run
import context_runs


class Stand:
    """Every port of the run, each request it is asked kept in `asked`."""

    def __init__(self):
        self.asked = []

    def answer(self, root, ident, status):
        self.asked.append("answer")
        return {"id": ident, "status": status}

    def design(self, root, transaction):
        self.asked.append("design")
        return "0001"

    def find(self, root, transaction, decision):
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
        return "r46"

    def deliver(self, root, ident, resolution):
        return {"id": ident, "status": "delivered"}


def ran(tmp_path, mode):
    stand = Stand()
    ports = context_run.Ports(transactions=stand, designers=stand, shapers=stand, batches=stand, backlog=stand,
                              context=stand, measurement=stand, pause=lambda: None)
    context_run.receive(tmp_path, "t1", ports, said=lambda _text: None, mode=mode)
    return stand.asked


def test_an_involved_transaction_makes_no_designers_request(tmp_path):
    assert "design" not in ran(tmp_path, context_runs.INVOLVED)


def test_a_delegated_transaction_is_designed(tmp_path):
    assert "design" in ran(tmp_path, context_runs.DELEGATED)
