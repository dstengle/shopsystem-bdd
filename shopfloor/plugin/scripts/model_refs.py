"""The references a file of the specification or of the shop makes, kept as they are read and resolved once every node is:
a part of Model (model_facts)."""
import re

import shop_ids
from model_work import FROZEN_KINDS


class ReferenceReading:
    def want(self, ident, kind, where):
        self._wanted = getattr(self, "_wanted", [])
        self._wanted.append((ident, kind, where))

    def frozen_request(self, ident):
        """Whether `ident` is a request of this context kept only in the frozen .shop/work/requests/."""
        head, _, rest = str(ident).partition("/")
        if head != "request" or not self.path or not rest.startswith(self.path + "/") or ident in self.nodes:
            return False
        return (self.layout.work / "requests" / (rest.rsplit("/", 1)[-1] + ".md")).is_file()

    def moved(self, ident):
        """Whether `ident` is a requirement or group id that spec/moves.json maps (spec_moves)."""
        import spec_moves
        short = str(ident).rpartition("/")[2]
        return short in spec_moves.load(self.root)

    def check_refs(self):
        for ident, kind, where in getattr(self, "_wanted", []):
            if str(ident).partition("/")[0] in FROZEN_KINDS:
                continue        # a reference into the frozen .shop/work/ is history, never resolved (D5)
            if ident in self.history:
                continue        # a retired universal condition a decision still rests on (b240 phase 14)
            if self.frozen_request(ident):
                continue        # a request of the frozen queue is history too (D7): its file is still there
            if shop_ids.held(self.root, ident, self.path):
                continue        # an item or a batch a record is about, by the file that holds it (b49)
            if self.moved(ident):
                continue        # a requirement moved by the domain contract (0.38.0): spec/moves.json resolves it
            if re.fullmatch(r"quote-(\d+)", str(ident)) and (self.layout.quotes /
                                                             ("%s.md" % str(ident)[6:])).is_file():
                continue        # a quote of the person's words, kept as .shop/quotes/<n>.md (b435)
            if str(ident).endswith("@0.29") and kind is None:
                self.resolve_req(ident, where)      # a 0.29 id is history, looked up by its form alone
            if kind is None and ident not in self.nodes:
                self.dangling.append(f"{where}: {ident} names nothing in this repository")
            elif kind is not None and self.nodes.get(ident) != kind:
                self.dangling.append(f"{where}: {ident} is not a {kind} in this repository")
