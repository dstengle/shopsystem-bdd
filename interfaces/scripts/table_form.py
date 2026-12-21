"""The form of a TOML table that is kept, held: its keys, the type of each, the ones it needs, and tables told apart by a
name each says once."""


class Malformed(Exception):
    """The file kept is not of its form."""


def named(tables, key, kind, read_one):
    """{name: what `read_one` reads of its table}, each name said once."""
    out = {}
    for table in tables:
        if not isinstance(table, dict):
            raise Malformed("each %s is a table" % kind)
        name = table.get(key)
        if not isinstance(name, str) or not name.strip():
            raise Malformed("a %s has no %s" % (kind, key))
        if name in out:
            raise Malformed("the %s `%s` is said twice" % (kind, name))
        out[name] = read_one(table, "the %s `%s`" % (kind, name))
    return out


def held(table, keys, what, needed=()):
    """Raises Malformed unless each key of the table is one of `keys` and of its type, and each of `needed` says
    something."""
    for key, value in table.items():
        if key not in keys:
            raise Malformed("%s has no key %s" % (what, key))
        if not isinstance(value, keys[key]):
            raise Malformed("%s of %s is not a %s" % (key, what, keys[key].__name__))
    for key in needed:
        if not table.get(key, "").strip():
            raise Malformed("%s has no %s" % (what, key))
