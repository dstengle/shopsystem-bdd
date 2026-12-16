"""The reading of requests by scripts/spec: .shop/requests/q<n>.md, in the form `work request` and `work sync` write
(r19, r112; requests r27, r32: a request another context asked on its issue names the issue, not an origin); the frozen .shop/work/requests/ is not read (workflow simplification plan 9, D7). Its lines, their outcomes and its upstream are facts (design model v5, C20): line/3, outcome/3, upstream/2."""

import datetime
import re

from model_parse import as_list, frontmatter, section
from plumbing import layout

SECTIONS = {"Ask", "Offer", "Lines", "Outcomes", "Questions", "Answers", "Resolution", "Reasons", "Counter-proposals",
            "Into", "Comments"}


class RequestReading:
    """Model's reading of .shop/requests/."""

    def read_requests(self):
        for path in sorted(layout.located(self.root).requests.glob("*.md")):
            data, body = frontmatter(path.read_text())
            where = self.rel(path)
            wrong = self.request_form(data, body, path)
            if wrong:
                self.problems.append(f"{where}: not the form `shop work request` writes: {wrong}")
                continue
            self.check_id(data["id"], "request", where)
            self.node(data["id"], "request")
            self.status(data["id"], "request", data["status"], path)
            self.unread(data, path)
            self.request_links(data, body, where)

    def request_links(self, data, body, where):
        """The asker, the part_of and source (request-only relations, not the parts' and initiatives'), the resolution."""
        ident = data["id"]
        self.fact("asker", ident, str(data["asker"]).strip())
        for rel, key in (("req_part_of", "part_of"), ("req_source", "source")):
            for ref in as_list(data.get(key)):
                self.fact(rel, ident, self.qualify(ref))
                if rel == "req_part_of" and str(ref).startswith("job-thread/"):
                    self.fact("req_thread", ident)
        if data.get("issue") and str(data["asker"]).strip() not in ("internal", self.context):
            self.fact("req_issue", ident)       # asked of this context on its thread, its origin (checking r218)
        for ref in as_list(data.get("raised_for")):
            if str(ref).startswith("request/"):     # the kind is judged from the id
                self.fact("req_raised_for", ident, self.qualify(ref))
        asked = self.context and str(data["asker"]).strip() == self.context
        upstream = str(data.get("upstream") or "").strip()
        theirs = asked and upstream and upstream != self.context    # this context asked another (checking r219)
        for line in section(body, "Resolution"):
            m = re.match(r"^(\d+)\.\s+(\S+)", line)
            if m:
                self.fact("resolution_of_line", ident, int(m.group(1)))     # entry n resolves line n
                req = None if theirs else self.resolve_req(m.group(2), where)   # the upstream's id, not this spec's
                if req:
                    self.fact("resolution", ident, req)
        self.request_lines(ident, data, body)

    def request_lines(self, ident, data, body):
        """line(Q, N, Text), outcome(Q, N, O) with O the outcome's first word, upstream(Q, X) with X this context, and
        the request's age when it is dated."""
        for name, fact in (("Lines", "line"), ("Outcomes", "outcome")):
            for entry in section(body, name):
                m = re.match(r"^(\d+)\.\s+(.+)$", entry.strip())
                if m:
                    text = m.group(2).strip()
                    self.fact(fact, ident, int(m.group(1)), re.split(r"[\s:]", text)[0] if fact == "outcome" else text)
        if data.get("upstream") or self.context:     # a request to an upstream names it (requests r27)
            self.fact("upstream", ident, str(data.get("upstream") or self.context).strip())
        try:
            self.fact("age", ident, (self.today - datetime.date.fromisoformat(str(data["date"]))).days)
        except (KeyError, ValueError):
            pass

    def request_form(self, data, body, path):
        """What keeps a request from being of the form requests' Implementation gives, or None."""
        ident = str(data.get("id", ""))
        if not re.fullmatch(r"q\d+", path.stem) or ident.rsplit("/", 1)[-1] != path.stem:
            return "its file is named q<n>.md, the q<n> of its id"
        if data.get("kind") != "request":
            return "kind is not request"
        for key in ("asker", "status"):
            if not data.get(key):
                return f"no {key}"
        raised = data.get("raised_for") and str(data["asker"]).strip() != "internal"
        if not (data.get("part_of") or data.get("source") or raised or data.get("issue")):
            return "neither part_of nor source nor issue"
        if data.get("turn") not in ("asker", "upstream"):
            return "turn is not asker or upstream"
        sections = [l[3:].strip() for l in body.splitlines() if l.startswith("## ")]
        if "Lines" not in sections:
            return "no '## Lines' section"
        other = [s for s in sections if s not in SECTIONS]
        if other:
            return f"a section other than {', '.join(sorted(SECTIONS))}: {other[0]}"
        return None
