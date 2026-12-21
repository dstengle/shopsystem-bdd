"""Two requirements of one capability that share a requirement title (items r179, b581): pytest-bdd collects one
scenario of the two, as spec check's v_s2 finds on a spec; the readiness bar refuses an item whose requirements, laid
on its copy, make a requirement title of a capability one's and another's, naming the requirement title (`shared`)."""
import backlog_lines
import spec_read


def shared(copy, blocks):
    """A reason for each requirement of the item whose title another of its capability has too, in the laid copy."""
    reasons = []
    for block in blocks:
        path = backlog_lines.capability_file(copy, block.capability)
        if not block.groups or not path.is_file():
            continue
        laid = spec_read.capability(path).groups
        for mine in block.groups:
            others = [r.id for r in laid if r.title == mine.title and r.id != mine.id]
            if others:
                reasons.append("%s#%s: the requirement title \"%s\" is the title of %s too: give the requirement a title "
                               "of its own" % (block.capability, mine.id, mine.title,
                                               ", ".join("%s#%s" % (block.capability, r) for r in others)))
    return reasons
