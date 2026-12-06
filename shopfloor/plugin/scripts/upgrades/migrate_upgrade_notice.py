"""What `shop migrate upgrade` commits and where it pushes, said before it does (upgrades r66, b110): to the session
offered the upgrade, so the person's yes is given knowing it, and by `migrate upgrade` itself before its first step."""
from plumbing import shop_files


def offer(here, there, steps, shop):
    """What a session is told of a pending upgrade: the two releases, each step's line, that it runs only on the
    person's yes, and that it commits and pushes."""
    return ("This repository is on plugin version %s and the plugin is on %s. Offer the person the upgrade from %s to %s, "
            "which applies:\n%s\nRun `shop migrate upgrade` (python3 %s migrate upgrade) only on the person's yes: it "
            "commits every upgrade step in one commit and pushes that commit.\n"
            % (here, there, here, there, "\n".join("  " + line for line in steps), shop))


def notice(root):
    """The line `migrate upgrade` prints before its first step: the branch it commits on and the remote it pushes to,
    or that it pushes nothing, on a detached HEAD or a branch whose remote the repository does not have."""
    branch = shop_files.branch_of(root)
    if branch is None:
        return "migrate upgrade commits every upgrade step in one commit on a detached HEAD and pushes nothing"
    name = shop_files.remote(root, branch)
    if name not in shop_files.git(root, "remote").split():
        return ("migrate upgrade commits every upgrade step in one commit on %s and pushes nothing: there is no "
                "remote %s" % (branch, name))
    return "migrate upgrade commits every upgrade step in one commit on %s and pushes it to %s" % (branch, name)
