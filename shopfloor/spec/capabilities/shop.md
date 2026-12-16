---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/shop
kind: capability
title: Shop
narrator: the person
group: service
module: execution
specifies: service shop
language: codified-2
retired: [g2, r2, g28, r28, g21, r21, g3, r3]
unbuilt: [r33]
---

# Shop

## Purpose
The bounded contexts a shop keeps, each by its id under the product of the shop.

## Behaviour
### [g1] A bounded context entrusted to the shop is kept
- [r1] When the person entrusts a bounded context with an id, the shop service shall keep the bounded context in the shop and complete the request.

### [g4] The bounded contexts the shop keeps are listed
- [r4] When the person lists the shop, the shop service shall return every bounded context that is in the shop.

### [g5] A shop that keeps no bounded context lists this bounded context
- [r5] While no bounded context is in the shop, when the person lists the shop, the shop service shall return this bounded context.

### [g6] The shop's product id is the product's id
- [r6] While the product of the shop has an id, if the person entrusts a bounded context with another id that the id does not cover, then the shop service shall refuse the request and name the id.

### [g7] A bounded context with an id out of the context id form is not entrusted to the shop
- [r7] If the person entrusts a bounded context with an id that does not conform to the context id form, then the shop service shall refuse the request and name the id.

### [g12] A shop that keeps no bounded context fails its inspection
- [r12] While no bounded context is in the shop, if the person inspects the shop, then the shop service shall fail the check and name the context configuration.

### [g8] A kept bounded context whose id is out of the context id form fails the inspection of the shop
- [r8] While a bounded context whose id does not conform to the context id form is in the shop, if the person inspects the shop, then the shop service shall fail the check and name the id.

### [g9] A shop of a repository with no plugin version file fails its inspection
- [r9] While this repository has no plugin version file, if the person inspects the shop, then the shop service shall fail the check and name this repository.

### [g10] A shop of a repository whose plugin version file holds no version fails its inspection
- [r10] While a plugin version file of this repository holds no version, if the person inspects the shop, then the shop service shall fail the check and name the plugin version file.

### [g11] A shop that keeps its configuration passes its inspection
- [r11] While a bounded context whose id conforms to the context id form is in the shop and this repository has a plugin version file that holds a version, when the person inspects the shop, the shop service shall complete the request.

### [g13] A context configuration out of its form fails the inspection of the shop
- [r13] While the context configuration does not conform to the context configuration form, if the person inspects the shop, then the shop service shall fail the check and name the context configuration.

### [g14] A layout file that has a spec folder moves the bounded context's spec
- [r14] While a context folder holds a layout file that has a spec folder, when the person locates the context folder, the shop service shall return the spec folder of the layout file.

### [g15] A context folder with no layout file keeps the default layout
- [r15] While a context folder holds no layout file, when the person locates the context folder, the shop service shall return the default layout.

### [g16] A layout file out of its form is not read
- [r16] While a context folder holds a layout file that does not conform to the layout file form, if the person locates the context folder, then the shop service shall refuse the request and name the layout file.

### [g17] A repository with no spec keeps its default layout, not an outer context's
- [r17] While a context folder holds this repository and this repository holds no index file and this repository holds no layout file, when the person locates the context folder of this repository, the shop service shall return the default layout.

### [g18] A shop file lists the context folders of its shop
- [r18] While a shop folder holds a shop file that holds a context folder, when the person locates the contexts of the shop folder, the shop service shall return every context folder that the shop file holds.

### [g19] A shop folder whose shop file lists no context folder is its one context folder
- [r19] While a shop folder holds no shop file that holds a context folder, when the person locates the contexts of the shop folder, the shop service shall return the shop folder.

### [g20] A shop folder that lists context folders and holds no bounded context is not located
- [r20] While a shop folder holds a shop file that holds a context folder and the shop folder holds no index file and the shop folder holds no layout file, if the person locates the shop folder, then the shop service shall refuse the request and name the shop file.

### [g22] Keeping a bounded context refuses a project folder outside the shop folder
- [r22] If the person entrusts a bounded context with an id and a project folder that no shop folder holds, then the shop service shall refuse the request and name the project folder.

### [g23] A shop whose settings give an agent role an agent model outside the delivery settings form fails its inspection naming the agent role
- [r23] While a settings file holds an agent role and the agent model of the agent role does not conform to the delivery settings form, if the person inspects the shop, then the shop service shall fail the check and name the agent role.

### [g24] A context folder given to the shop program is the one the plugin tool works from
- [r24] When the person runs a plugin tool with a context folder, the shop service shall locate the context folder and complete the request.

### [g25] A shop whose settings give an agent role an agent effort outside the delivery settings form fails its inspection naming the agent role
- [r25] While a settings file holds an agent role and the agent effort of the agent role does not conform to the delivery settings form, if the person inspects the shop, then the shop service shall fail the check and name the agent role.

### [g26] A shop whose settings give an agent role a plugin agent outside the delivery settings form fails its inspection naming the agent role
- [r26] While a settings file holds an agent role and the plugin agent of the agent role does not conform to the delivery settings form, if the person inspects the shop, then the shop service shall fail the check and name the agent role.

### [g27] A shop whose settings hold a node setting outside the delivery settings form fails its inspection naming the node setting
- [r27] While a settings file holds a node setting and the node setting does not conform to the delivery settings form, if the person inspects the shop, then the shop service shall fail the check and name the node setting.

### [g32] A bounded context kept with a project folder is founded there with the context scaffold and listed in the shop file
- [r29] When the person entrusts a bounded context with an id and a project folder, the shop service shall keep the bounded context in the shop, keep a shop file that holds the project folder, keep a context scaffold in the project folder, keep a layout file in the project folder, keep a shop directory in the project folder, keep a pytest configuration in the project folder and complete the request.

### [g29] A bounded context kept with a project folder and a context purpose has the context purpose in its index file
- [r30] When the person entrusts a bounded context with an id and a project folder and a context purpose, the shop service shall keep an index file in the project folder that has the context purpose and complete the request.

### [g30] A bounded context is not kept twice under one id without a project folder
- [r31] While a bounded context that has an id is in the shop, if the person entrusts a bounded context with the id and without a project folder, then the shop service shall refuse the request and name the id.

### [g31] A bounded context kept again with its project folder completes the context scaffold there
- [r32] While a bounded context that has an id is in the shop and a shop file holds a project folder, when the person entrusts a bounded context with the id and the project folder, the shop service shall keep a context scaffold in the project folder and complete the request.

```given
the tracked file `shop.toml` holds:
  [contexts]
  messaging = "messaging"
the tracked file `messaging/spec/index.md` holds:
  ---
  id: bounded-context/example.org/acme/messaging
  kind: bounded-context
  language: codified-2
  ---

  # messaging
the tracked file `messaging/.shop/contexts.toml` holds:
  contexts = ["bounded-context/example.org/acme/messaging"]
```

### [g33] The shop program runs one node of a batch's graph and gives a review reply's findings, and a context's paths name its backlog, delivery settings, plugin-version file and scratch folder
- [r33] While this repository has a shop directory that holds a settings file and the shop directory holds a scratch folder, when the person locates the context folder of this repository, the shop service shall return the backlog, the settings file, the plugin version file of this repository and the scratch folder.

