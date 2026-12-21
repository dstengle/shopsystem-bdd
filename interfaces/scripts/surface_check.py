"""The surfaces service's check: a surface held to the domain model of its bounded context."""


def faults(surface, model):
    """Each fault of the surface, a line each; none when it passes."""
    return _absent(surface, model)


def _absent(surface, model):
    """Each object, attribute and operation a state names that the domain model does not hold."""
    out = []
    for state in surface.states:
        named = [("attribute", n, model.attributes) if "." in n else ("object", n, model.objects) for n in state.shows]
        named += [("operation", n, model.operations) for n in (*state.offers, *filter(None, [state.concerns]))]
        out += ["the %s `%s` is not in the domain model of `%s` (surface state `%s`)"
                % (what, name, surface.context, state.kind) for what, name, held in named if name not in held]
    return out
