"""The field a file names its module by (decision 0153): `module:`, else the old field `area:` a file not yet upgraded
to 0.46.0 still says, which the 0.46.0 step "modules" (migrate_upgrade_modules) rewrites; the readers outside this
package read the old field only through this module until every reader reads `module:` alone (b927)."""

OLD = "area"                  # the old field, and the old first header cell of the Composition table
FIELDS = ("module", OLD)      # the fields that name a file's module, the one read first first


def module_of(data):
    """The module a file's frontmatter `data` names: its `module:`, else its old field; "" when it names none."""
    return str(next((data[f] for f in FIELDS if data.get(f)), ""))
