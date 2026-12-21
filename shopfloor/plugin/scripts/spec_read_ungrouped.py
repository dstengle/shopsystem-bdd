"""A requirement of a codified capability file that stands without a group (i1759), read for spec_read:

    ### [r<n>] <title>
    <its line, a paragraph of one or more lines of text>
    serves: <job>, ...

and its given block, where it has them, as a group has them. It is kept as a group of one whose id is the requirement's
own, `r<n>`, so what reads a capability's groups reads it too; `alone(group)` tells it from a group `g<n>`. A capability
holds one form: one with requirements in groups and requirements in none is a problem (`mixed`). `WRITES` matches the
line of a capability file that gives a live requirement its id, in either form."""
import re

WRITES = re.compile(r"^(?:- |### )\[(r[1-9]\d*)\] \S")
LINE = re.compile(r"^### \[(r[1-9]\d*)\] \S.*\n\n*((?:(?!serves:|graph:|Relied on by:|#|```|- ).+(?:\n|\Z))+)", re.MULTILINE)


def lines(text):
    """[(r<n>, its line)] of the requirements of a capability file's text, each under its own heading."""
    return [(rid, " ".join(line.split())) for rid, line in LINE.findall(text)]


def alone(group):
    """Whether the group read is a requirement that stands without one."""
    return group.id.startswith("r")


class UngroupedLines:
    """The part of spec_read's Reader that reads the paragraph under a requirement's own heading, the open group."""

    def paragraph(self, n, line, requirement):
        """A line of text under the heading: the requirement's line, made by `requirement`, or its next words; text
        after the paragraph's end is a problem."""
        found = self.group.requirements
        if not found:
            found.append(requirement(self.group.id, line.strip(), n))
            self.paragraph_end = n
        elif self.paragraph_end == n - 1:
            found[-1] = found[-1]._replace(text=found[-1].text + " " + line.strip())
            self.paragraph_end = n
        else:
            self.problem(n, f"{self.group.id} has text after its line")

    def mixed(self):
        """The problem of a capability of both forms, at its first requirement that no group has."""
        bare = [g for g in self.groups if alone(g)]
        if bare and len(bare) < len(self.groups):
            self.problem(bare[0].line_no, f"the capability {self.name} has requirements in groups and requirements in "
                                          f"no group ({', '.join(g.id for g in bare)}); write them all in one form")
