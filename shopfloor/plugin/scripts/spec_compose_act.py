"""The act that a verb's slots give in a line form (composition r8, r17, r24): the verb, the things it takes, each with
its owner, picked out by its determiner and its clause (spec_compose_picked) and put in its order
(spec_compose_ordered), joined "x, y and z", and the second object its frame takes after a fixed word, picked out as
they are, for the trigger (spec_compose_request) and the response (spec_compose)."""
import spec_rgl
from spec_compose_facts import REQUEST
from spec_compose_ordered import Ordering


class Act(Ordering):
    """The acts of one form over the vocabulary of `root`."""

    def taking(self, frames, thing):
        """Those of `frames` whose object a thing may be."""
        return [f for f in frames if f.object in self.above(thing)]

    def taking_second(self, frames, thing):
        """Those of `frames` whose second object a thing may be."""
        return [f for f in frames if f.second in self.above(thing)]

    @staticmethod
    def alone(frames, has_object, has_second):
        """Whether an act is said with its verb alone: a frame takes no object, the form gives none, and it gives no
        second object that another of the verb's frames takes beside one."""
        return (not has_object and any(f.object is None for f in frames)
                and not (has_second and any(f.second for f in frames)))

    def nouns(self, owned, slot_kind, response=False):
        """The noun phrase of each (thing, owner, Picked), a thing "the" once an earlier one has said it. What the line
        has named is left as it was: the caller says the things once, however many frames take them."""
        before, built = self.named(), []
        for thing, owner, picked in owned:
            built.append(self.noun(thing, slot_kind, response and thing == REQUEST, owner, picked))
            self.say_picked(thing, owner, picked)
        self.name_again(before)
        return built

    @staticmethod
    def joined(nouns, slot_kind):
        """The argument of one noun phrase, or of several, "x, y and z" (and-list)."""
        K = spec_rgl.kid(slot_kind)
        if len(nouns) == 1:
            return (K + "_One", nouns[0])
        *others, one, two = nouns
        tree = (K + "_Two", one, two)
        for noun in reversed(others):
            tree = (K + "_More", noun, tree)
        return (K + "_And", tree)

    def act(self, slots, subject, taken, response=False):
        """[(frame, its arguments)] of the verb, the objects and their owners, and the second object where the act has a
        slot for it, that `slots` hold: one for each frame that takes them all, the kinds of its slots nearest them
        first."""
        verb, what, of, *after = slots
        mine = self.acting([subject], taken, second=bool(after))
        said = self.pick(verb, [f.verb for f in mine])
        mine = [f for f in mine if f.verb == said]
        if self.alone(mine, self.names([what]), self.names(after)):
            self.owned(what, of, [])     # an owner of no object, or a list of them, is refused
            self.none(after)
            return [(f, ()) for f in mine if f.object is None]
        things = []
        for held in self.each(what) or [None]:
            things.append(self.take(what, held, self.objects(mine)))
            mine = self.taking(mine, things[-1])
        owned = self.owned(what, of, things)
        mine, second = self.second(after, mine)
        mine.sort(key=lambda f: sum(self.above(thing).index(f.object) for thing in things)
                  + (self.above(second).index(f.second) if second else 0))
        built = [(f, (self.joined(self.nouns(owned, f.object, response), f.object),)) for f in mine]
        for one in owned:
            self.say_picked(*one)
        if second:
            picked = self.picked_out(after[0], None, second, None)
            built = [(f, (*args, self.arg(second, f.second, response and second == REQUEST, picked=picked)))
                     for f, args in built]
            self.say_picked(second, None, picked)
        return built

    def second(self, after, frames):
        """(those of `frames` that take what the slot `after` holds, the second object it holds or None)."""
        if not self.names(after) and any(f.second is None for f in frames):
            return [f for f in frames if f.second is None], None
        held = self.pick(after[0], self.seconds(frames))
        return self.taking_second(frames, held), held
