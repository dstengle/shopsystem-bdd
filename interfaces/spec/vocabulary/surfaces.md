---
id: vocabulary/missingmass.io/shopsystem/interfaces/surfaces
kind: vocabulary
module: surfaces
---

# The words of surfaces

## Terms

- **the person** (proper noun) → actor the person. The human the context works for.
- **the surfaces service** (proper noun) → service surfaces. What checks a surface against the domain model of the bounded context whose part of an interface it is.
- **check** (verb, action) → operation surfaces.check. Compare what a surface shows and offers in each of its surface states with the domain model of its bounded context, giving each fault. Forms: checks, checked. Redefines: request. Frame: <actor> checks <surface>.
- **surface** (noun) → object surface. What the part of an interface that is one bounded context's shows and offers in each of its states, naming no page, region or width.
- **surface name** (noun) → object surface name. What a surface is called.
- **purpose** (noun) → object purpose. What a surface is for, in one sentence.
- **bounded context** (noun) → object bounded context. The part of a product whose part of an interface a surface is. Redefines: base.
- **domain model** (noun) → object domain model. The objects, attributes and operations a bounded context declares, the domain model of a surface being that of its bounded context.
- **legibility** (attribute) → attribute domain model.legibility. Whether a domain model can be read.
- **readable** (adjective) → value domain model.legibility readable. Said of a domain model that can be read.
- **not readable** (adjective) → value domain model.legibility not readable. Said of a domain model that cannot be read.
- **object** (noun) → object object. A thing a domain model declares, which a surface state may show.
- **attribute** (noun) → object attribute. What a domain model declares an object to have, which a surface state may show.
- **operation** (noun) → object operation. What a service of a domain model does on request, which a surface state may offer.
- **refusal** (noun) → object refusal. A way the domain model says an operation can be refused.
- **surface state** (noun) → object surface state. One of the states of a surface, with what the surface shows and offers in it, or said not to apply.
- **kind** (attribute) → attribute surface state.kind. Which of the closed list of kinds of state a surface state is.
- **filled** (adjective) → value surface state.kind filled. Said of a surface state in which the surface has something to show.
- **empty** (adjective) → value surface state.kind empty. Said of a surface state in which the surface has nothing to show.
- **refused** (noun) → value surface state.kind refused. The kind of a surface state in which an operation the surface offers was refused. Redefines: request.
- **applicability** (attribute) → attribute surface state.applicability. Whether a surface state applies to its surface.
- **applicable** (adjective) → value surface state.applicability applicable. Said of a surface state that applies to its surface.
- **not applicable** (adjective) → value surface state.applicability not applicable. Said of a surface state that is said not to apply to its surface.
- **reason** (noun) → object reason. Why a surface state does not apply. Redefines: request.
- **show** (verb, state) → relation surface state.shows. A surface state gives an object or an attribute of a domain model to be seen. Forms: shows, shown. Frame: <surface state> shows <object>. Frame: <surface state> shows <attribute>.
- **offer** (verb, state) → relation surface state.offers. A surface state lets an operation be requested. Forms: offers, offered. Frame: <surface state> offers <operation>.
- **concern** (verb, state) → relation surface state.concerns. A surface state is the one in which an operation was refused. Forms: concerns, concerned. Frame: <surface state> concerns <operation>.
- **the surface form** (proper noun) → object surface form. What a surface is written to follow, so that it can be read.
