"""The upgrade steps a plugin's release withholds (i1770, i1773, upgrades r80, r81): `migrate upgrade` runs no step named
here while the plugin's release is in its window [from, before), whatever the repository's release (r80), and
`migrate status` offers none to a repository with a plugin version file of release 0.24.0 or later (r81); a query of
a repository before 0.24.0, or with no plugin version file, still returns every upgrade step (r10, r11). The 0.85.0
step "requirement groups" drops the group tags a context's scenario handlers dispatch on, so no 0.85.x after 0.85.0
runs it in any repository until it moves a context's tests from group ids to requirement ids too."""
from plumbing import layout

from upgrades import migrate_upgrade_groups

WITHHELD = {migrate_upgrade_groups.NAME: ("0.85.1", "0.86.0")}
QUERIED = "0.24.0"     # the oldest repository release a query withholds a step from (r81; r10 below it)


def number(version):
    return tuple(int(part) for part in version.split("."))


def withheld(name, release):
    """Whether the plugin's release `release` (a tuple of numbers) withholds the step named `name` from an upgrade."""
    window = WITHHELD.get(name)
    return window is not None and number(window[0]) <= release < number(window[1])


def unqueried(name, release, here, recorded):
    """Whether a query leaves out the step named `name`: one the plugin's release `release` withholds, of a repository
    of release `here` (a tuple of numbers) not before 0.24.0 whose plugin version file is `recorded` (r10, r11, r81)."""
    return recorded and here >= number(QUERIED) and withheld(name, release)


def held(name, release, here, queried):
    """Whether `migrate` leaves out the step named `name`: of a query, `queried` the root of the repository it reads
    (r10, r11, r81); of an upgrade, `queried` falsy (r80)."""
    if not queried:
        return withheld(name, release)
    return unqueried(name, release, here, layout.located(queried).plugin_version.is_file())
