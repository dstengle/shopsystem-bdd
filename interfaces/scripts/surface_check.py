"""The surfaces service's check: a surface held to the domain model of its bounded context."""


def faults(surface, model):
    """Each fault of the surface, a line each; none when it passes."""
    return (_absent(surface, model) + _unsaid(surface, model) + _unreasoned(surface) + _showing(surface)
            + _offering(surface))


def _unreasoned(surface):
    """Each state said not to apply with no reason."""
    return ["%s is said not to apply with no reason" % _named(state)
            for state in surface.states if not state.applies and not state.reason]


def _showing(surface):
    """Each state said not to apply that shows an object or an attribute, with every one it shows."""
    return ["%s is said not to apply and shows %s"
            % (_named(state), ", ".join("the %s `%s`" % (_shown(name), name) for name in state.shows))
            for state in surface.states if not state.applies and state.shows]


def _offering(surface):
    """Each state said not to apply that offers an operation, with every one it offers."""
    return ["%s is said not to apply and offers %s"
            % (_named(state), ", ".join("the operation `%s`" % name for name in state.offers))
            for state in surface.states if not state.applies and state.offers]


def _shown(name):
    """What a name a state shows is of: an attribute is named as <object>.<attribute>."""
    return "attribute" if "." in name else "object"


def _named(state):
    return "the surface state `%s`%s" % (state.kind, " of the operation `%s`" % state.concerns if state.concerns else "")


def _unsaid(surface, model):
    """Each kind of state left unsaid: filled, empty, and refused for each operation that can be refused and that
    a state that applies offers. A state said not to apply is said."""
    said = {state.kind for state in surface.states}
    out = ["the surface state `%s` is not said" % kind for kind in ("filled", "empty") if kind not in said]
    concerned = {state.concerns for state in surface.states if state.kind == "refused"}
    offered = dict.fromkeys(name for state in surface.states if state.applies
                             for name in state.offers)     # each once, in order
    return out + ["the operation `%s` can be refused and no surface state `refused` concerns it" % name
                  for name in offered if name in model.refusable and name not in concerned]


def _absent(surface, model):
    """Each object and attribute a state shows and operation it offers that the domain model does not hold."""
    out = []
    for state in surface.states:
        held_of = {"object": model.objects, "attribute": model.attributes}
        named = [(_shown(n), n, held_of[_shown(n)]) for n in state.shows]
        named += [("operation", n, model.operations) for n in state.offers]
        out += ["the %s `%s` is not in the domain model of `%s` (surface state `%s`)"
                % (what, name, surface.context, state.kind) for what, name, held in named if name not in held]
    return out
