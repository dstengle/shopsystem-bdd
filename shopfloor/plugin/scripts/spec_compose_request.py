"""The trigger of a line form (composition r9, r18, r19, r22, r47): the request an actor makes, with each parameter the
parameter slots give and without each the missing parameter slot holds, by spec_rgl_ops' funs: "the person shows a
roadmap with the heading `a` and the scale `b` and without a note".

The actor is one the model declares, or a kind of agent by its noun, "a session" where the line first names it. Its
verb is an operation's, or one of no operation that takes nothing after it, "a session starts" (r47).

The parameters are all of one request, so each narrows the frames the next is of, and none is given twice."""
import spec_rgl
import spec_rgl_ops
from spec_compose_act import Act
from spec_compose_facts import bare
from spec_compose_form import MISSING, PARAMETERS, TRIGGER


def _list(stem, role, members):
    """The list of parameters given (role P) or absent (A), joined by "and"."""
    tree = ("%s_%s1" % (stem, role), members[-1])
    for member in reversed(members[:-1]):
        tree = ("%s_%s2" % (stem, role), member, tree)
    return tree


class Request(Act):
    """The trigger of one form over the vocabulary of `root`."""

    def trigger(self):
        """([each event the trigger's slots give], the frames they take)."""
        actor = self.pick(TRIGGER[0], self.agents)
        subjects = {kind: self.arg(actor, kind) for kind in self.above(actor)}     # said before the objects are
        if actor not in self.kind_of:
            self.say(actor)
        acts = self.act(TRIGGER[1:], actor, self.triggers)
        frames = [f for f, _ in acts]
        if not self.names((*sum(PARAMETERS, ()), MISSING)):
            return [(spec_rgl.kid(f.subject) + "_Event", subjects[f.subject], (f.fun, *args))
                    for f, args in acts], frames
        params, events = self.request(frames), []
        for f, args in acts:
            if f.fun in params:
                request = "q_%s_%s_%s" % (spec_rgl.slug(f.verb), *f.fun.rsplit("_", 2)[1:])
                events.append((spec_rgl.kid(f.subject) + "_Request", subjects[f.subject],
                               (request, *args, params[f.fun])))
        return events, frames

    def request(self, frames):
        """{a frame's fun: its request's parameters, given and absent} of each of `frames` that takes them all."""
        given, named = {f.fun: [] for f in frames}, []
        for slots in PARAMETERS:
            if self.names(slots):
                name, said = self.parameter(slots, frames, named)
                named.append(name)
                frames = [f for f in frames if f.fun in said]
                given = {f.fun: given[f.fun] + [said[f.fun]] for f in frames}
        absent = {f.fun: [] for f in frames}
        for held in self.each(MISSING):
            every = self.parameters(frames, named)
            named.append(self.take(MISSING, held, list(every)))
            entries = every[named[-1]]
            frames = [f for f, _, _ in entries]
            absent = {f.fun: absent[f.fun] + [(self.stem(operation, p) + ("_NoFlag" if p.type == "flag" else "_No"),)]
                      for f, operation, p in entries}
            if self.said & set(self.owners(named[-1])):
                self.say(named[-1])      # "an epic without a title": "the title" after it is the epic's
        return {f.fun: self.params(spec_rgl_ops.oid(f.entry.term.operation), given[f.fun], absent[f.fun])
                for f in frames}

    @staticmethod
    def params(O, given, absent):
        """"with" the parameters given, "without" the absent ones, or both."""
        lists = [_list(O, role, members) for role, members in (("P", given), ("A", absent)) if members]
        return (O + "_" + ("With" if given else "") + ("Without" if absent else ""), *lists)

    @staticmethod
    def stem(operation, p):
        return "%s_%s" % (spec_rgl_ops.oid(operation), spec_rgl.slug(p.name))

    def parameter(self, slots, frames, named):
        """(the parameter that `slots` name, none of `named`, {a frame's fun: the parameter as said} of each frame whose
        request takes it)."""
        name_slot, value_slot, of = slots
        every = self.parameters(frames, named)
        name = self.pick(name_slot, list(every))
        entries = every[name]
        value = self.pick(value_slot, self.parameter_values(entries),
                          optional=any(p.type != "object" for _, _, p in entries))
        owner = self.pick(of, self.parameter_owners(entries, value), optional=True)
        said = self.parameter_takers(entries, value, owner)
        self.say(value, owner)
        return name, said

    def parameter_takers(self, entries, value, owner):
        """{a frame's fun: the parameter as said} of each of `entries` that takes the value and the owner."""
        said = {f.fun: self.parameter_said(self.stem(operation, p), p, value, owner) for f, operation, p in entries}
        return {fun: tree for fun, tree in said.items() if tree}

    def parameter_said(self, P, p, value, owner):
        """"the text `a`", "the tier `check`", "a tag", "the title of a list", "a text" or a flag's "the draft"; None
        of a parameter the value or the owner is none of."""
        if p.type == "object":
            kind = next((k for k in self.above(value) if k in p.targets), None) if value else None
            return kind and ("%s_Is_%s" % (P, spec_rgl.kid(kind)), self.noun(value, kind, owner=owner))
        if owner:
            found = [(T, k) for T, ks in self.parameter_attributes(p) for k in self.above(owner) if k in ks]
            return found and ("%s_Of_%s" % (P, found[0][0]), ("%s_Of_%s" % (found[0][0], spec_rgl.kid(found[0][1])),
                                                              self.noun(owner, found[0][1])))
        if value is None:
            return (P + ("_Flag" if p.type == "flag" else "_Some"),)
        if p.type == "values":
            return bare(value) in p.values and (P + "_Is", ("%s_v_%s" % (P, spec_rgl.slug(bare(value))),))
        return p.type != "flag" and (P + "_Is", ("CodeLit", value))
