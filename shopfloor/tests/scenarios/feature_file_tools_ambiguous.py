"""feature-file-tools' capability of a step that has an ambiguous text (scenarios r48, b733): a requirement that uses
`no-noun`, `rc-object` and `named` ("no file that the `w` stage holds") in the construct catalogue's context with the
rows `file | in | worktree` and `file | in | stage`, so that the code written bare ("no file in `w`") reads two ways
(`prepare`); its Then, every step of the feature `features generate` wrote parsing to one tree in the step grammar 4
under its keyword (`check`). With another requirement of the group that uses `named` and the code (`two`, scenarios
r50, b737), LINE2 beside LINE in one group, the code naming a worktree in one line and a stage in the other
(`prepare_two`); its Then, the group's scenario kept."""
import re

LINE = ("While a worktree holds no file that the `w` stage holds, when the person runs `work start`, `work` shall exit "
        "successfully.")
LINE2 = "While the `w` worktree holds a file, when the person runs `work start`, `work` shall exit successfully."
USED = {"no-noun", "rc-object", "named"}


def mine(w, kind):
    """True when the Givens describe a requirement that uses no-noun, rc-object and named, and a step that has
    something (its ambiguous text, which no Given brings in as a kind)."""
    used = {o.strip("`") for v, a, o, pos in w["facts"] if v == "use" and pos and isinstance(o, str)
            and kind(w, a) == "requirement"}
    return USED <= used and any(v == "has" and pos and kind(w, a) == "step" for v, a, _, pos in w["facts"])


def two(w, kind):
    """True when the Givens describe a requirement that uses no-noun, rc-object, named and a code, and another
    requirement of the same group that uses named and the code."""
    used = {}
    for v, a, o, pos in w["facts"]:
        if v == "use" and pos and isinstance(o, str) and kind(w, a) == "requirement":
            used.setdefault(a, set()).add(o.strip("`") if o.startswith("`") else ("code", o))
    group = {r: g for v, g, r, pos in w["facts"] if v == "has" and pos and kind(w, g) == "requirement group"}
    return any(USED <= u1 and "named" in u2 and group.get(r1) is not None and group.get(r1) == group.get(r2)
               and any(isinstance(c, tuple) for c in u1 & u2)
               for r1, u1 in used.items() for r2, u2 in used.items() if r1 != r2)


def prepare_two(step, w, capability, index):
    """The capability of LINE and LINE2 in one group, the code `w` a stage in one and a worktree in the other."""
    prepare(step, w, capability, index, "- [r2] %s\n" % LINE2)


def prepare(step, w, capability, index, more=""):
    """The capability of LINE, in the construct catalogue's context given the row `file | in | stage`."""
    capability(step.repo, "### [g1] ambiguous\n- [r1] %s\n%s" % (LINE, more))
    text = index.read_text().replace("| file | in | worktree |  |\n", "| file | in | worktree |  |\n"
                                     "| file | in | stage |  |\n", 1)
    index.write_text(text)
    w["ambiguous"] = True


def check(repo, name):
    """AssertionError naming each step of the feature `name` that parses to more than one tree."""
    import spec_steps4_code
    text = (repo / "features" / ("%s.feature" % name)).read_text()
    steps, keyword = [], None
    for word, step in re.findall(r"^    (Given|When|Then|And|But) (.*)$", text, re.MULTILINE):
        keyword = keyword if word in ("And", "But") else word.lower()
        steps.append((keyword, step))
    assert steps, text
    ambiguous = [s for k, s in steps if len(spec_steps4_code.readings(repo, k, s)) > 1]
    assert not ambiguous, (ambiguous, text)
