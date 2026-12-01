"""The field a file of an earlier release names its module by (decision 0153): `module:`, else the old field `area:`,
which the 0.46.0 step "modules" rewrites; read by the upgrade steps' scratch copy (migrate_upgrade_scratch) alone, every
reader outside this package reading `module:` alone (plumbing.frontmatter's `module_of`, b927)."""

OLD = "area"                  # the old field, and the old first header cell of the Composition table
FIELDS = ("module", OLD)      # the fields that name a file's module, the one read first first


def module_of(data):
    """The module a file's frontmatter `data` names: its `module:`, else its old field; "" when it names none."""
    return str(next((data[f] for f in FIELDS if data.get(f)), ""))
