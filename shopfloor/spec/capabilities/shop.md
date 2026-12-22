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
unbuilt: [r34, r35]
---

# Shop

## Purpose
The bounded contexts a shop keeps, each by its id under the product of the shop.

## Behaviour
### [r1] A bounded context entrusted to the shop is kept
When the person entrusts a bounded context with an id, the shop service shall keep the bounded context in the shop and complete the request.

### [r4] The bounded contexts the shop keeps are listed
When the person lists the shop, the shop service shall return every bounded context that is in the shop.

### [r5] A shop that keeps no bounded context lists this bounded context
While no bounded context is in the shop, when the person lists the shop, the shop service shall return this bounded context.

### [r6] The shop's product id is the product's id
While the product of the shop has an id, if the person entrusts a bounded context with another id that the id does not cover, then the shop service shall refuse the request and name the id.

### [r7] A bounded context with an id out of the context id form is not entrusted to the shop
If the person entrusts a bounded context with an id that does not conform to the context id form, then the shop service shall refuse the request and name the id.

### [r12] A shop that keeps no bounded context fails its inspection
While no bounded context is in the shop, if the person inspects the shop, then the shop service shall fail the check and name the context configuration.

### [r8] A kept bounded context whose id is out of the context id form fails the inspection of the shop
While a bounded context whose id does not conform to the context id form is in the shop, if the person inspects the shop, then the shop service shall fail the check and name the id.

### [r9] A shop of a repository with no plugin version file fails its inspection
While this repository has no plugin version file, if the person inspects the shop, then the shop service shall fail the check and name this repository.

### [r10] A shop of a repository whose plugin version file holds no version fails its inspection
While a plugin version file of this repository holds no version, if the person inspects the shop, then the shop service shall fail the check and name the plugin version file.

### [r11] A shop that keeps its configuration passes its inspection
While a bounded context whose id conforms to the context id form is in the shop and this repository has a plugin version file that holds a version, when the person inspects the shop, the shop service shall complete the request.

### [r13] A context configuration out of its form fails the inspection of the shop
While the context configuration does not conform to the context configuration form, if the person inspects the shop, then the shop service shall fail the check and name the context configuration.

### [r14] A layout file that has a spec folder moves the bounded context's spec
While a context folder holds a layout file that has a spec folder, when the person locates the context folder, the shop service shall return the spec folder of the layout file.

### [r15] A context folder with no layout file keeps the default layout
While a context folder holds no layout file, when the person locates the context folder, the shop service shall return the default layout.

### [r16] A layout file out of its form is not read
While a context folder holds a layout file that does not conform to the layout file form, if the person locates the context folder, then the shop service shall refuse the request and name the layout file.

### [r17] A repository with no spec keeps its default layout, not an outer context's
While a context folder holds this repository and this repository holds no index file and this repository holds no layout file, when the person locates the context folder of this repository, the shop service shall return the default layout.

### [r18] A shop file lists the context folders of its shop
While a shop folder holds a shop file that holds a context folder, when the person locates the contexts of the shop folder, the shop service shall return every context folder that the shop file holds.

### [r19] A shop folder whose shop file lists no context folder is its one context folder
While a shop folder holds no shop file that holds a context folder, when the person locates the contexts of the shop folder, the shop service shall return the shop folder.

### [r20] A shop folder that lists context folders and holds no bounded context is not located
While a shop folder holds a shop file that holds a context folder and the shop folder holds no index file and the shop folder holds no layout file, if the person locates the shop folder, then the shop service shall refuse the request and name the shop file.

### [r22] Keeping a bounded context refuses a project folder outside the shop folder
If the person entrusts a bounded context with an id and a project folder that no shop folder holds, then the shop service shall refuse the request and name the project folder.

### [r23] A shop whose settings give an agent role an agent model outside the delivery settings form fails its inspection naming the agent role
While a settings file holds an agent role and the agent model of the agent role does not conform to the delivery settings form, if the person inspects the shop, then the shop service shall fail the check and name the agent role.

### [r24] A context folder given to the shop program is the one the plugin tool works from
When the person runs a plugin tool with a context folder, the shop service shall locate the context folder and complete the request.

### [r25] A shop whose settings give an agent role an agent effort outside the delivery settings form fails its inspection naming the agent role
While a settings file holds an agent role and the agent effort of the agent role does not conform to the delivery settings form, if the person inspects the shop, then the shop service shall fail the check and name the agent role.

### [r26] A shop whose settings give an agent role a plugin agent outside the delivery settings form fails its inspection naming the agent role
While a settings file holds an agent role and the plugin agent of the agent role does not conform to the delivery settings form, if the person inspects the shop, then the shop service shall fail the check and name the agent role.

### [r27] A shop whose settings hold a node setting outside the delivery settings form fails its inspection naming the node setting
While a settings file holds a node setting and the node setting does not conform to the delivery settings form, if the person inspects the shop, then the shop service shall fail the check and name the node setting.

### [r29] A bounded context kept with a project folder is founded there with the context scaffold and listed in the shop file
When the person entrusts a bounded context with an id and a project folder, the shop service shall keep the bounded context in the shop, keep a shop file that holds the project folder, keep a context scaffold in the project folder, keep a layout file in the project folder, keep a shop directory in the project folder, keep a pytest configuration in the project folder and complete the request.

### [r30] A bounded context kept with a project folder and a context purpose has the context purpose in its index file
When the person entrusts a bounded context with an id and a project folder and a context purpose, the shop service shall keep an index file in the project folder that has the context purpose and complete the request.

### [r31] A bounded context is not kept twice under one id without a project folder
While a bounded context that has an id is in the shop, if the person entrusts a bounded context with the id and without a project folder, then the shop service shall refuse the request and name the id.

### [r32] A bounded context kept again with its project folder completes the context scaffold there
While a bounded context that has an id is in the shop and a shop file holds a project folder, when the person entrusts a bounded context with the id and the project folder, the shop service shall keep a context scaffold in the project folder and complete the request.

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

### [r33] The shop program runs one node of a batch's graph and gives a review reply's findings, and a context's paths name its backlog, delivery settings, plugin-version file and scratch folder
While this repository has a shop directory that holds a settings file and the shop directory holds a scratch folder, when the person locates the context folder of this repository, the shop service shall return the backlog, the settings file, the plugin version file of this repository and the scratch folder.

### [r34] A context folder given after any subcommand of a plugin tool is the one the plugin tool works from
While a plugin tool has a context folder, when the person runs the plugin tool without a context folder, the shop service shall locate the context folder of the plugin tool and complete the request.

### [r35] Two different context folders given before and after the plugin tool's subcommand are refused
While a plugin tool has a context folder, if the person runs the plugin tool with another context folder, then the shop service shall refuse the request and name the context folder and the context folder of the plugin tool.

