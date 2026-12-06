"""What `shop migrate upgrade` commits and pushes, said to the session offered the upgrade before it runs (upgrades
r66, b110), so the person's yes is given knowing it."""


def offer(here, there, steps, shop):
    """What a session is told of a pending upgrade: the two releases, each step's line, that it runs only on the
    person's yes, and that it commits and pushes."""
    return ("This repository is on plugin version %s and the plugin is on %s. Offer the person the upgrade from %s to %s, "
            "which applies:\n%s\nRun `shop migrate upgrade` (python3 %s migrate upgrade) only on the person's yes: it "
            "commits every upgrade step in one commit and pushes that commit.\n"
            % (here, there, here, there, "\n".join("  " + line for line in steps), shop))
