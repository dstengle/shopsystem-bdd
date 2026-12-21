"""The channels service's check: the drawing of a page held to what the surface in each of its places shows and offers.
What the page has beside that is no fault."""


def faults(places, surfaces, drawing, kind):
    """Each fault of the page, a line each; none when it passes. `surfaces` is {name: the surface}."""
    return [fault for place in places for fault in _of_place(place, elements(surfaces[place.surface], kind), drawing)]


def elements(surface, kind):
    """What the surface shows and offers in its states of the kind, each once, in order; nothing in a state said not to
    apply."""
    return list(dict.fromkeys(name for state in surface.states if state.kind == kind and state.applies
                              for name in (*state.shows, *state.offers)))


def _of_place(place, expected, drawing):
    out = ["the channel says no role and name for the element `%s` in the place `%s`" % (name, place.name)
           for name in expected if name not in place.elements]
    drawn = [node for node in drawing.below() if place.sought.finds(node)]
    if not drawn:
        return out + ["the place `%s` is not drawn: %s" % (place.name, place.sought)]
    inside = [node for part in drawn for node in part.below()]
    return out + ["the element `%s` is not drawn in the place `%s`: %s" % (name, place.name, place.elements[name])
                  for name in expected if name in place.elements and not any(map(place.elements[name].finds, inside))]
