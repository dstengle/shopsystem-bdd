"""A relation no line can say (checking r192, b186): in a context with a domain model, each relation of an object whose
phrase stands for no preposition (neither `has`, read as `of`, `holds`, read as `in`, nor one of spec_vocabulary_terms'
PREPOSITIONS) and that no vocabulary entry means, as the warning `w_unnamed_relation` naming the relation qualified by
its module (`<module>.<object>.<phrase>`): spec_vocabulary_terms' `rows` makes no row of it and no verb names it, so
the grammar reads no phrase of it. A warning, not an error: a relation of a live context may wait for its entry."""
import domain_model
import spec_vocabulary
from spec_vocabulary_terms import PREPOSITIONS

CODE = "w_unnamed_relation"
STANDING = ("has", "holds", *PREPOSITIONS)


def problems(root):
    """(CODE, relation, message) of each such relation of the context at `root`, sorted; none with no `spec/modules/`."""
    if not domain_model.exists(root):
        return []
    model = domain_model.load(root)
    meant = {(e.element.module, e.element.id) for e in spec_vocabulary.entries(root)
             if e.element and e.element.kind == "relation"}
    out = []
    for obj in model.objects.values():
        for rel in obj.relations:
            ident = "%s.%s" % (obj.name, rel.phrase)
            if rel.phrase in STANDING or (obj.module, ident) in meant:
                continue
            out.append((CODE, "%s.%s" % (obj.module, ident), "%s: the relation %s of %s stands for no preposition "
                        "and no vocabulary entry means it (write a verb `→ relation %s`)" % (
                            obj.where.rpartition(":")[0] or obj.where, rel.phrase, obj.name, ident)))
    return sorted(set(out))
