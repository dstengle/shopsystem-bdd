"""feature-file-tools' capabilities of every, only, counts and two (b273): the lines of the collections review
(.shop/records/2026-11-15-collections-review.md, its c1, c6, c7, c10, c11, c12, c15, c19, c20) said in the construct
catalogue's context (`grammar/corpus/constructs/`), one requirement each, and what the scenario `features generate` writes of
each must hold.

`kind` picks the lines a scenario's Givens describe (`LINES`' key); `check` reads the feature back for its Then: a
counter-example (r117-r119, r128, r134), the precondition satisfied (r114, r129), the boundary of a count (r115), each instance a Given
introduces (r116; of a printed thing's holds and of an order, r131, r132; of a thing a response names by its
owner, scenarios#r33, an indexical or a While part's, r34, r35) and no step that asserts an act `only` allows (r118)."""
import re

# (line, [patterns its scenario must hold], [patterns it must not])
COUNTER = r"(?:Then|And) `work` does not print the %s\n"
LINES = {
    "every": [
        ("When the person runs `work status` on a worktree, `work` shall print every file in the worktree.",
         [r"And the worktree w1 does not hold the file f3\n", COUNTER % "file f3", r"`work` prints the file f1\n"], []),
        ("When the person runs `work status`, `work` shall print every stage whose status is `done`.",
         [r"And the status of the stage s3 is `open`\n", COUNTER % "stage s3", r"`work` prints the stage s2\n"], [])],
    "only": [
        ("When the person runs `work status` on a worktree, `work` shall print only files in the worktree.",
         [r"And the worktree w1 does not hold the file f1\n", COUNTER % "file f1"], [r"`work` prints the file"]),
        ("When the person runs `work status`, `work` shall print only stages whose status is `done`.",
         [r"And the status of the stage s1 is `open`\n", COUNTER % "stage s1"], [r"`work` prints the stage"])],
    "only-one": [     # i1807: the only's counter-example and the count's, the count asserted, no act on a member
        ("When the person runs `work status` on a worktree, `work` shall print only one file in the worktree.",
         [r"And the worktree w1 does not hold the file f1\n", COUNTER % "file f1", r"And the worktree w1 holds the file f2\n",
          r"And the worktree w1 holds the file f3\n", r"`work` prints one file in the worktree w1\n"],
         [r"a file f4", r"`work` prints the file"]),
        ("When the person runs `work status`, `work` shall print only one stage whose status is `done`.",
         [r"And the status of the stage s1 is `open`\n", COUNTER % "stage s1", r"And the status of the stage s3 is `done`\n",
          r"`work` prints one stage whose status is `done`\n"], [r"a stage s4", r"`work` prints the stage"]),
        ("When the person runs `work status`, `work` shall print only one file.",
         [r"And a file f2\n", r"Then `work` prints one file\n"], [r"a file f3", r"prints? the file"])],
    "upper": [
        ("When the person runs `work status`, `work` shall print exactly three files.",
         [r"And a file f4\n", r"Then `work` prints exactly three files\n"], [r"a file f5", r"prints the file"]),
        ("When the person runs `work status`, `work` shall print one file.",
         [r"And a file f2\n", r"Then `work` prints one file\n"], [r"a file f3", r"prints the file"]),
        ("When the person runs `work status`, `work` shall print fewer than three files.",
         [r"And a file f3\n", r"Then `work` prints fewer than three files\n"], [r"a file f4", r"print the file"]),
        ("When the person runs `work status` on a worktree, `work` shall print at most three files in the worktree.",
         [r"And the worktree w1 holds the file f4\n", r"Then `work` prints at most three files in the worktree w1\n"],
         [r"a file f5", r"print the file"])],
    "capped": [     # b296: one K2 past the bound of a count over the row of a response's object, held by no step
        ("When the person runs `work status`, `work` shall print a worktree that holds at most three files.",
         [r"Given a file f1\n", r"And a file f4\n",
          r"Then `work` prints the worktree w1\n    And the worktree w1 holds at most three files\n"],
         [r"a file f5", r"holds the file"]),
        (("When the person runs `work status`, `work` shall print a worktree that holds fewer than three files "
          "whose version is `2.0.0`."),
         [r"Given a file f1\n", r"And a file f3\n", r"And the version of the file f3 is `2.0.0`\n",
          r"And the worktree w1 holds fewer than three files whose version is `2.0.0`\n"],
         [r"a file f4", r"holds the file"])],
    "excluded": [     # b732: the counter-example of every takes a value the precondition's no box does not deny
        (("While no stage is `low`, when the person runs `work status`, `work` shall print every stage whose priority "
          "is `urgent`."),
         [r"And the priority of the stage s3 is `high`\n", COUNTER % "stage s3", r"`work` prints the stage s2\n"],
         [r"priority of the stage s3 is `low`"])],
    "denied": [     # b743: the no boxes deny every other value, the counter-example of every has no value of it
        (("While no stage is `low` and no stage is `high`, when the person runs `work status`, `work` shall print "
          "every stage whose priority is `urgent`."),
         [r"And the stage s3 has no priority\n", COUNTER % "stage s3", r"`work` prints the stage s2\n"],
         [r"priority of the stage s3 is"])],
    "satisfy": [
        (("While a stage has a line and every line of the stage is `accepted`, when the person runs `work status`, "
         "`work` shall print the stage."),
         [r"And the outcome of the line l1 is `accepted`\n"], [r"line l2"])],
    "negated": [     # b310: every over a negated value, satisfied by a Given of the value negated
        (("While a stage has a line and every line of the stage is not `refused`, when the person runs `work status`, "
         "`work` shall print the stage."),
         [r"And the outcome of the line l1 is not `refused`\n", r"Then `work` prints the stage s1\n"], [r"line l2"])],
    "compared": [     # b319: every over a comparison of two values, the K brought in with a value that meets it
        (("While the version of every file is not after the version of the `a` file, when the person runs `work "
          "start`, `work` shall print the `a` file."),
         [r"Given a file f1\n    And the version of the file f1 is `1\.0\.0`\n",
          r"And the version of the `a` file is `(?:1\.0\.0|2\.0\.0|2\.5\.0)`\n"], [r"file f2"])],
    "boundary": [
        (("While a worktree holds at least two files, when the person runs `work status`, `work` shall print the "
         "worktree."), 2),
        (("While a worktree holds at most two files, when the person runs `work status`, `work` shall print the "
         "worktree."), 2),
        (("While a worktree holds exactly two files, when the person runs `work status`, `work` shall print the "
         "worktree."), 2),
        (("While a worktree holds more than two files, when the person runs `work status`, `work` shall print the "
         "worktree."), 3),
        (("While a worktree holds fewer than two files, when the person runs `work status`, `work` shall print the "
         "worktree."), 1),
        (("While a worktree holds a file and the number of files in the worktree is more than three, when the person "
         "runs `work status`, `work` shall print the worktree."), 4)],
    "noholds": [     # b299: the counter-example a file the worktree does not hold, the Then said of no file
        ("When the person runs `work status`, `work` shall print a worktree that holds no file.",
         [r"Given a file f1\n", r"Then `work` prints the worktree w1\n", r"And the worktree w1 holds no file\n"],
         [r"holds the file f1", r"Given a worktree"])],
    "invariant": [      # i1702: an always line that holds every thing of a thing, its row a world's own (`ROWS`)
        ("A worktree of a session always holds every file of the session.",
         [r"And the session s1 has the worktree w1\n", r"And the session s1 has the file f2\n",
          r"Then the worktree w1 holds the file f1\n    And the worktree w1 holds the file f2\n"],
         [r"When ", r"does not hold"])],
    "two": [
        ("When the person runs `work status`, `work` shall print two files.", [], []),
        ("When the person runs `work status`, `work` shall print a worktree that holds two files.", [], [])],
    "held": [       # b286: the held thing of a printed thing's holds Then brought in
        ("When the person runs `work status`, `work` shall print a worktree that holds a file.", [], [])],
    "ordered": [    # b286: the order-by example, each member brought in
        (("When the person runs `work start`, `work` shall print a worktree that holds a file, ordered by version, in "
          "descending order."), [], [])],
    "owned": [      # b416: the thing a response names by its owner, a trigger's thing, brought in with its row
        ("When the person runs `work status` on a stage, `work` shall print the lines of the stage.", [], []),
        ("When the person runs `work status` on a session, `work` shall print the worktree of the session.", [], [])],
    "owned-this": [     # b421: the owner an indexical, this K
        ("When the person runs `work status`, `work` shall print the push of this command.", [], [])],
    "owned-while": [    # b421: the owner a While part's thing
        (("While a stage is `open`, when the person runs `work status`, `work` shall print the lines of the stage."),
         [], [])],
}


# the constructs each world reads (b880): a Given that says another fails its scenario (`unread`)
READS = {"denied": ("and-condition", "no-noun", "every"), "excluded": ("no-noun", "every"),
         "negated": ("every", "not-condition"), "compared": ("every", "value-compare"),
         "capped": ("count", "holds-relation"), "ordered": ("order-by",),
         "held": ("holds-relation", "rc-subject"), "owned": ("of-relation",), "owned-this": ("of-relation", "this"),
         "owned-while": ("of-relation", "while"), "satisfy": ("every",), "noholds": ("no-noun", "holds-relation"),
         "boundary": (), "two": ("two",), "upper": (), "only": ("only",), "every": ("every",),
         "only-one": ("only", "one"), "invariant": ("always-never", "every")}
# the rows of the context a world's line needs beside the catalogue context's (i1702)
ROWS = {"invariant": "| file | of | session |  |\n"}


def unread(w, name):
    """The constructs a Given says the requirement or its precondition uses that the world `name` does not read."""
    used = {o.strip("`") for v, _, o, pos in w["facts"] if v == "use" and pos and str(o).startswith("`")}
    return sorted(used - set(READS[name]))


def kind(w, K):
    """The lines the Givens describe: a precondition that uses every or holds a count, a requirement that uses two,
    every or only with a restriction, only beside one (i1807), or no-noun (b299), or has an upper bound (of a count over a row of a response's
    object: b296), a precondition of every over a not (b310) or over a comparison of two things' values (b319), every
    under a precondition of no-noun (b732), of two no boxes that deny every other value (b743); None for none of
    these."""
    facts = {(v, K(w, a), b if str(b).startswith("`") else K(w, b)) for v, a, b, pos in w["facts"] if pos}
    if {("use", "precondition", "`no-noun`"), ("use", "requirement", "`every`")} <= facts:     # b732
        return "denied" if ("use", "precondition", "`and-condition`") in facts else "excluded"     # b743
    if {("use", "requirement", "`always-never`"), ("use", "requirement", "`every`")} <= facts:     # i1702
        return "invariant"
    if {("use", "requirement", "`only`"), ("use", "requirement", "`one`")} <= facts:     # i1807
        return "only-one"
    if {("use", "precondition", "`every`"), ("use", "precondition", "`value-compare`")} <= facts:     # b319
        return "compared"
    if {("use", "precondition", "`every`"), ("use", "precondition", "`not-condition`")} <= facts:
        return "negated"
    if {("use", "requirement", "`count`"), ("use", "requirement", "`holds-relation`"),
            ("has", "requirement", "upper bound")} <= facts:     # b296
        return "capped"
    if ("mention", "step", "instance") in facts:     # b286: a step that mentions an instance no Given introduces
        if ("use", "requirement", "`order-by`") in facts:
            return "ordered"
        if {("use", "requirement", "`holds-relation`"), ("use", "requirement", "`rc-subject`")} <= facts:
            return "held"
        if ("use", "requirement", "`of-relation`") in facts:     # b416, b421
            for code in ("this", "while"):
                if ("use", "requirement", "`%s`" % code) in facts:
                    return "owned-" + code
            return "owned"
    for fact, name in ((("use", "precondition", "`every`"), "satisfy"), (("use", "requirement", "`no-noun`"), "noholds"),
                       (("holds", "precondition", "count"), "boundary"),
                       (("use", "requirement", "`two`"), "two"), (("has", "requirement", "upper bound"), "upper"),
                       (("use", "requirement", "`only`"), "only"), (("use", "requirement", "`every`"), "every")):
        if fact in facts:
            return name
    return None


def requirements(name):
    """The requirements of a capability of the lines `name` picks."""
    return "\n".join("### [r%d] %s %d\n%s\n" % (k, name, k, line[0]) for k, line in enumerate(LINES[name], 1))


def scenarios(text):
    """[(requirement number, the scenario's text)] of a feature."""
    parts = re.split(r"^  @r(\d+)$", text, flags=re.MULTILINE)[1:]
    return [(int(parts[k]), parts[k + 1]) for k in range(0, len(parts), 2)]


def introduced(text):
    """Each instance a scenario mentions that no given step and no when step brings in (a when step's "a K x1", the
    thing its request makes, b418)."""
    brought = set(re.findall(r"^    (?:Given|And) an? [a-z ]+? ([a-z]\d+)$", text, re.MULTILINE))
    brought |= set(re.findall(r"\ban? [a-z -]+? ([a-z]\d+)\b", "\n".join(re.findall(r"^    When (.*)$", text,
                                                                                       re.MULTILINE))))
    named = set(re.findall(r"\bthe [a-z]+ ([a-z]\d+)\b", text))
    return named - brought


def check(name, text, what):
    """AssertionError naming the requirement and the pattern when a scenario of the feature lacks what `what` asks:
    "counter-example", "satisfy", "boundary", "introduce" or "assert" (no step asserting what only allows)."""
    found = dict(scenarios(text))
    assert len(found) == len(LINES[name]), text
    for g, line in enumerate(LINES[name], 1):
        s = found[g]
        if what == "boundary":
            held = re.findall(r"^    And the worktree w1 holds the file f\d+$", s, re.MULTILINE)
            assert len(held) == line[1], (g, line[1], s)
            assert not introduced(s), (g, introduced(s), s)
        elif what == "introduce":
            assert not introduced(s), (g, introduced(s), s)
        elif what == "assert":
            assert not any(re.search(p, s) for p in line[2]), (g, line[2], s)
        else:
            missing = [p for p in line[1] if not re.search(p, s)] + [p for p in line[2] if re.search(p, s)]
            assert not missing, (g, missing, s)


def bind(w, K):
    """The code a Given says the precondition uses, of the excluded lines: the value their no box denies (b732)."""
    if kind(w, K) == "excluded":
        w["values"].update({b: "`low`" for v, a, b, pos in w["facts"]
                            if v == "use" and pos and K(w, a) == "precondition" and not b.startswith("`")
                            and w["kinds"].get(b) in (None, "code")})


def unused(text, code):
    """AssertionError naming the scenario when a step that names a counter-example's member (the thing a scenario's
    Then says is not printed) holds `code` (b732)."""
    for g, s in scenarios(text):
        members = re.findall(r"^    (?:Then|And) `work` does not print the ([a-z]+ [a-z]\d+)$", s, re.MULTILINE)
        assert members, (g, "no counter-example", s)
        said = [line for line in s.split("\n") for m in members if re.search(r"\b%s\b" % m, line) and code in line]
        assert not said, (g, code, said, s)


def valueless(text, code):
    """AssertionError naming the scenario when a counter-example's member (the thing a scenario's Then says is not
    printed) is not said to have no value of the attribute, `has-no-value` (b743)."""
    assert code == "`has-no-value`", code
    for g, s in scenarios(text):
        members = re.findall(r"^    (?:Then|And) `work` does not print the ([a-z]+ [a-z]\d+)$", s, re.MULTILINE)
        assert members, (g, "no counter-example", s)
        for m in members:
            assert re.search(r"^    (?:Given|And) the %s has no [a-z ]+$" % m, s, re.MULTILINE), (g, m, s)
