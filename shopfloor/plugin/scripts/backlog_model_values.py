"""A model line that adds a value to a model attribute (applying r80, i1772): an item's `attributes:` member line that
gives values to an attribute the element declares (with values, typed or bare) is merged into the element's own
attributes line, not laid as a second one (the first of which the model reader would take): that line keeps one
attribute of the name, in its place, its values every value of both, the item's in its order, then the element's the
item leaves out (`merge`)."""
import re

ATTRIBUTES = "attributes:"
SEPARATOR = re.compile(r"\s*([|<])\s*")


def _valued(item):
    """(name, [values], separator) of an attribute item `name: v | v` (`<` an ordered one), else None."""
    name, colon, values = item.partition(":")
    if not colon or "→" in item or "->" in item or not name.strip():
        return None
    parts = [v for v in SEPARATOR.split(values.strip()) if v]
    separator = "<" if "<" in parts else "|"
    found = [v for v in parts if v not in ("|", "<")]
    return (name.strip(), found, separator) if found else None


def _segments(line):
    """The `;` segments of an `attributes:` member line, stripped."""
    return [s.strip() for s in line.strip()[len(ATTRIBUTES):].split(";") if s.strip()]


def _items(segment):
    return [i.strip() for i in segment.split(",")]


def _named(item):
    """The name of an attribute item declared with values, typed (`name (type)`) or bare (`name`), else None."""
    valued = _valued(item)
    if valued:
        return valued[0]
    if ":" in item or "→" in item or "->" in item:
        return None
    return re.sub(r"\s*\(\w+\)$", "", item).strip() or None


def _declared(body, at, end, name):
    """(index of the element's attributes line, segment index, item index) declaring `name` with its values, its type
    or bare, or None."""
    for n in range(at + 1, end):
        if not body[n].strip().startswith(ATTRIBUTES):
            continue
        for s, segment in enumerate(_segments(body[n])):
            for i, item in enumerate(_items(segment)):
                if _named(item) == name:
                    return n, s, i
    return None


TYPED = re.compile(r"^(.+?)\s*\((\w+)\)$")


def _keep_type(old, i):
    """Bare names before the typed item `old[i]` take its type (the model reader gives each pending bare name the type of
    the typed item that ends them): before that item is given values, the last of them is written with its type, so
    none of them turns text."""
    typed = TYPED.match(old[i])
    if not typed or ":" in old[i]:
        return
    for j in range(i - 1, -1, -1):
        if "→" in old[j] or "->" in old[j]:
            continue
        if old[j] and ":" not in old[j] and not TYPED.match(old[j]):
            old[j] = "%s (%s)" % (old[j], typed.group(2))
        return


def _joined(segments):
    return "  %s %s" % (ATTRIBUTES, "; ".join(segments))


def merge(body, at, end, members):
    """`members` without each valued attribute the element at `at` of `body` (its members ending at `end`) declares
    already (with values, typed or bare), those values merged into the element's line in `body` in place; a member
    line left with no attribute dropped."""
    out = []
    for member in members:
        if not member.strip().startswith(ATTRIBUTES):
            out.append(member)
            continue
        kept, merged_any = [], False
        for segment in _segments(member):
            items = []
            for item in _items(segment):
                valued = _valued(item)
                where = _declared(body, at, end, valued[0]) if valued else None
                if where is None:
                    items.append(item)
                    continue
                line, s, i = where
                segments = _segments(body[line])
                old = _items(segments[s])
                values = (_valued(old[i]) or (None, []))[1]
                merged = valued[1] + [v for v in values if v not in valued[1]]
                _keep_type(old, i)
                old[i] = "%s: %s" % (valued[0], (" %s " % valued[2]).join(merged))
                segments[s] = ", ".join(old)
                body[line] = _joined(segments)
                merged_any = True
            if items:
                kept.append(", ".join(items))
        if not merged_any:
            out.append(member)
        elif kept:
            out.append(_joined(kept))
    return out
