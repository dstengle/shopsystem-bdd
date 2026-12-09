"""How a langgraph program compares values in a While condition (graphs r34, i1275), embedded in the program's source
before spec_program_runtime's by spec_program_source: an attribute's value with the clause's value, spec_lf_order's
four-argument `cmp` (`compared`), and one thing's value with another's, spec_lf_compare's `cmp2(x, T, op, y)`
(`compared2`), each value's point in its attribute's order as the program holds it (`orders`, `<kind>.<attribute>`:
{order, values}), `after` and `before` in that order, `same` the same value or the same point."""
import re


def value(x, env):
    """A referent's value as the clause says it, the object `env` binds it to where it binds one; else a code bare."""
    if isinstance(x, dict) and "ref" in x:
        return env.get(x["ref"], (x.get("value") or "").strip("`"))
    return str(x).strip("`")


def point(order, v):
    """The point of the value `v` in an attribute's order (spec_lf_order's `key`, its order and values as the program
    holds them), a tuple to compare, or None when it is no point of it."""
    v, how = str(v).strip("`\""), order.get("order")
    if how == "by number" and re.fullmatch(r"\d+(?:\.\d+)*", v):
        parts = [int(n) for n in v.split(".")][:6]
        return tuple(parts + [0] * (6 - len(parts)))
    if how == "number" and re.fullmatch(r"-?\d+(?:\.\d+)?", v):
        return (float(v),)
    if how == "time" and re.fullmatch(r"\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2})?Z?)?", v):
        return tuple(([int(n) for n in re.findall(r"\d+", v)] + [0] * 6)[:6])
    if how == "text":
        return (v,)
    if how == "as listed" and v in order.get("values", []):
        return (order["values"].index(v),)
    return None


def ordered(mine, theirs, op):
    """Whether the point `mine` comes `after` or `before` `theirs`; False when either is no point."""
    if mine is None or theirs is None:
        return False
    return mine > theirs if op == "after" else mine < theirs if op == "before" else False


def compared(args, env, orders):
    """Whether an attribute's value comes `after` or `before` the clause's value in the attribute's order."""
    x, term, op, bound = args
    order = orders.get("%s.%s" % (x["kind"], term), {})
    held = (env.get(x["ref"]) or {}).get(term)
    return held is not None and ordered(point(order, held), point(order, value(bound, env)), op)


def compared2(args, env, orders):
    """Whether one thing's value of an attribute comes `after` or `before` another thing's in the attribute's order,
    or is the `same` as it; False when either thing holds no value of it."""
    x, term, op, y = args
    mine, theirs = ((env.get(z["ref"]) or {}).get(term) for z in (x, y))
    if mine is None or theirs is None:
        return False
    at = [point(orders.get("%s.%s" % (z["kind"], term), {}), v) for z, v in ((x, mine), (y, theirs))]
    if op == "same":
        return str(mine).strip("`\"") == str(theirs).strip("`\"") or at[0] is not None and at[0] == at[1]
    return ordered(at[0], at[1], op)
