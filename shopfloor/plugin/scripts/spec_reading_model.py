"""An element of a module's model block, by its name, as the block writes it (specification-reading r9, r12, i1866), for
spec_reading. An object, a service, an event, an actor or an aggregate is given whole, its members with it; where none
has the name, each relation, attribute (one of its values names it too), operation or use case of that name, under the
header line of what it is a member of. A name may be written with its kind before it (`object item`, `relation
item.holds`, `operation backlog.shape`), as a vocabulary entry names an element, or with what it is a member of alone
(`item.holds`). The names are read off the block by domain_model_parse, line by line."""
import domain_model_parse

FENCE = "```model"


def parts(lines, opens):
    """[(the line that opens it, its lines)] of the parts of a text, a part opened by each line `opens` is true of, the
    comment lines right above that line in its part; first what comes before any, opened by None."""
    out = [(None, [])]
    for line in lines:
        if not opens(line):
            out[-1][1].append(line)
            continue
        above, before = [], out[-1][1]
        while before and before[-1].lstrip().startswith("#"):
            above.insert(0, before.pop())
        out.append((line, above + [line]))
    return out


def blocks(text):
    """(number of its first line, its lines) of each model block of a module's text."""
    out, inside = [], False
    for n, line in enumerate(text.splitlines(), 1):
        if inside and line.strip() == "```":
            inside = False
        elif inside:
            out[-1][1].append(line)
        elif line.strip() == FENCE:
            inside = True
            out.append((n + 1, []))
    return out


def _heads(reader):
    """The names of what a part declares, each beside its name with its kind."""
    found = [("object", o.name) for o in reader.objects] + [("service", s.name) for s in reader.services]
    found += [("event", e.phrase) for e in reader.events] + [("actor", a.name) for a in reader.actors]
    found += [("graph", ident) for ident, _, _ in reader.graphs]
    names = {name for _, name in found} | {"%s %s" % pair for pair in found}
    # an aggregate has the name of the object that is its root, which is given with it
    return names | {way for a in reader.aggregates for way in (a.name, "aggregate %s" % a.name)}


def _member(kind, owner, name):
    """The ways to name a member: alone, with its owner, and with its kind before that."""
    return {name, "%s.%s" % (owner, name), "%s %s.%s" % (kind, owner, name)}


def _members(reader, lines, first):
    """(names, text) of each member of a part: a relation or an attribute as the segment that declares it."""
    logical = domain_model_parse.logical(lines, first)
    owner = (reader.objects or reader.services or [None])[0]
    for use in reader.use_cases:
        yield {use.operation, "use case %s" % use.operation}, None
    for at, (n, indent, body) in enumerate(logical):
        if indent != 2 or owner is None:
            continue
        word, _, rest = body.partition(" ")
        if word == "relations:":
            for segment in filter(str.strip, rest.split(";")):
                yield _member("relation", owner.name, reader.relation(n, segment).phrase), "  relations: " + segment.strip()
        elif word == "attributes:":
            for segment in filter(str.strip, rest.split(";")):
                names = set()
                for found in reader.attributes(n, segment):
                    names |= _member("attribute", owner.name, found.name)
                    for value in found.values:
                        names |= {value, "value %s.%s %s" % (owner.name, found.name, value)}
                yield names, "  attributes: " + segment.strip()
        elif word == "lifecycle":
            name = rest.partition(":")[0].strip()
            yield _member("attribute", owner.name, name) | _member("lifecycle", owner.name, name), "  " + body
        elif word == "operation":
            outcomes = ["    " + text for _, deep, text in logical[at + 1:at + 2] if deep == 4]
            yield (_member("operation", owner.name, rest.partition("(")[0].strip()),
                   "\n".join(["  " + body] + outcomes))


def element(text, module, name):
    """The text of each element `name` names in the module `module`, whose file's text is `text`; None when none does."""
    name, whole, members = " ".join(name.split()), [], []
    for first, block in blocks(text):
        for head, lines in parts(block, lambda line: line[:1] not in ("", " ", "\t", "#")):
            if head is not None:
                reader = domain_model_parse.Reader("the module %s" % module, module).read(lines, first)
                if name in _heads(reader):
                    whole.append("\n".join(lines).rstrip())
                found = [said for names, said in _members(reader, lines, first) if name in names]
                if found:
                    members.append("\n".join([head.rstrip()] + [said for said in found if said]))
            first += len(lines)
    return "\n\n".join(whole or members) + "\n" if whole or members else None
