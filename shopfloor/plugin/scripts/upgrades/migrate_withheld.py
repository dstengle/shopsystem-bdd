"""The upgrade steps a plugin's release withholds (i1770, upgrades r78, r79): a step named here is not pending, so
neither `migrate status` offers it nor `migrate upgrade` runs it, while the plugin's release is in its window
[from, before) and the repository's release is not before the window's oldest repository release. The 0.85.0 step
"requirement groups" drops the group tags a context's scenario handlers dispatch on, so no 0.85.x after 0.85.0 offers
it to a repository of 0.84.0 or later until it moves a context's tests from group ids to requirement ids too."""
from upgrades import migrate_upgrade_groups

WITHHELD = {migrate_upgrade_groups.NAME: ("0.85.1", "0.86.0", "0.84.0")}


def number(version):
    return tuple(int(part) for part in version.split("."))


def withheld(name, release, here):
    """Whether the plugin's release `release` withholds the step named `name` from a repository of release `here`
    (each a tuple of numbers)."""
    window = WITHHELD.get(name)
    return (window is not None and number(window[0]) <= release < number(window[1])
            and here >= number(window[2]))
