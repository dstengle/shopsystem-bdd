---
id: capability/missingmass.io/shopsystem/interfaces/surfaces
kind: capability
title: Surfaces
narrator: the person
group: service
module: surfaces
specifies: service surfaces
language: codified-2
retired: [r7]
unbuilt: [r12, r13, r14]
---

# Surfaces

## Purpose
What a bounded context's part of an interface shows and offers in each of its states, written down and checked against the domain model of the bounded context.

## Behaviour
### [r1] A surface with no fault passes its check
When the person checks a surface, the surfaces service shall complete the request.

### [r2] An object the domain model does not have is a fault
While a surface exists and the domain model of the surface is `readable` and a surface state of the surface shows an object that the domain model does not hold, if the person checks the surface, then the surfaces service shall fail the check and name the object.

### [r3] An attribute the domain model does not have is a fault
While a surface exists and the domain model of the surface is `readable` and a surface state of the surface shows an attribute that the domain model does not hold, if the person checks the surface, then the surfaces service shall fail the check and name the attribute.

### [r4] An operation the domain model does not have is a fault
While a surface exists and the domain model of the surface is `readable` and a surface state of the surface offers an operation that the domain model does not hold, if the person checks the surface, then the surfaces service shall fail the check and name the operation.

### [r5] A filled state left unsaid is a fault
While a surface exists and the domain model of the surface is `readable` and the surface has no surface state whose kind is `filled`, if the person checks the surface, then the surfaces service shall fail the check and name a surface state whose kind is `filled`.

### [r6] An empty state left unsaid is a fault
While a surface exists and the domain model of the surface is `readable` and the surface has no surface state whose kind is `empty`, if the person checks the surface, then the surfaces service shall fail the check and name a surface state whose kind is `empty`.

### [r8] A state said not to apply with no reason is a fault
While a surface exists and the domain model of the surface is `readable` and a surface state of the surface is `not applicable` and the surface state has no reason, if the person checks the surface, then the surfaces service shall fail the check and name the surface state.

### [r9] A surface that does not exist is not checked
If the person checks a surface that does not exist, then the surfaces service shall refuse the request and name the surface.

### [r10] A surface whose domain model cannot be read is not checked
While a surface exists and the surface has no domain model whose legibility is `readable`, if the person checks the surface, then the surfaces service shall refuse the request and name the bounded context of the surface.

### [r12] A refused state left unsaid for an operation that a state that applies offers is a fault
While a surface exists and the domain model of the surface is `readable` and a surface state of the surface is `applicable` and the surface state offers an operation and the operation has a refusal and the surface has no surface state whose kind is `refused` that concerns the operation, if the person checks the surface, then the surfaces service shall fail the check, name the operation and name a surface state whose kind is `refused`.

### [r13] A state said not to apply that offers an operation is a fault
While a surface exists and the domain model of the surface is `readable` and a surface state of the surface is `not applicable` and the surface state offers an operation, if the person checks the surface, then the surfaces service shall fail the check, name the surface state and name the operation.

### [r14] A state said not to apply that shows an object or an attribute is a fault
While a surface exists and the domain model of the surface is `readable` and a surface state of the surface is `not applicable` and the surface state shows an object or the surface state shows an attribute, if the person checks the surface, then the surfaces service shall fail the check and name the surface state, and the surfaces service shall name every object that the surface state shows, and the surfaces service shall name every attribute that the surface state shows.

