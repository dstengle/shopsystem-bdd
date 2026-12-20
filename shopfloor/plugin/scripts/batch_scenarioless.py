"""`work batch review`'s check of the merged specification (reviews r35, i1702): a group with no scenario, spec check's
v_s3, refuses the submit, naming each group (or requirement no group has) and `v_s3`, before the tests run, so a
merged batch never leaves the context's spec check failing.

It reads the rule as model.lp says it, without solving the whole model: each requirement group, or requirement no
group has (i1761), of a codified-2 capability that is not of the `guarantees` group, and no scenario of the
capability's feature tagged with its `@g<n>` or `@r<n>` (the `generates` a scenario's tag makes)."""
import re

import spec_read
from plumbing import layout
from plumbing.shop_files import Refused

RULE = "v_s3"
LABEL = "a group has no scenario"
TAG = re.compile(r"(?<!\S)@([gr]\d+)(?!\S)")


def scenarioless(tree):
    """The ids `<capability>#g<n>` of the groups of the context folder `tree` that have no scenario, and
    `<capability>#r<n>` of its requirements no group has that have none, in order."""
    found = layout.located(tree)
    out = []
    for path in sorted(found.capabilities.glob("*.md")):
        if not spec_read.codified(path, (spec_read.MARKER4,)):
            continue
        doc = spec_read.capability(path, (spec_read.MARKER4,))
        if doc.frontmatter.get("group") == "guarantees":
            continue
        feature = found.feature(path.stem)
        text = feature.read_text() if feature.is_file() else ""
        tags = {t for line in text.splitlines() if line.lstrip().startswith("@") for t in TAG.findall(line)}
        out += ["%s#%s" % (path.stem, g.id) for g in doc.groups if g.id not in tags]
    return out


def check(tree, command, batch):
    """Refused, naming each group, or requirement no group has, with no scenario and `v_s3`, when the
    merged specification in `tree` has one."""
    groups = scenarioless(tree)
    if groups:
        raise Refused("%s: %s: %s %s: %s; run `shop features generate`, else reword the group's lines" % (
            command, batch, RULE, LABEL, ", ".join(groups)), reason=RULE,
            names=["%s:%s" % ("requirement" if "#r" in g else "requirement group", g) for g in groups])
