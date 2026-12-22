---
id: capability/missingmass.io/shopsystem/interfaces/channels
kind: capability
title: Channels
narrator: the person
group: service
module: channels
specifies: service channels
language: codified-2
retired: [r18, r28, r16, r39, r40]
unbuilt: [r52]
---

# Channels

## Purpose
What a channel says fills each place of its pages, checked on a page as a browser draws it against what the surface in each place says it shows and offers.

## Behaviour
### [r1] A page drawn with no fault passes its check
When the person checks a page with a channel and an address and a kind, the channels service shall complete the request.

### [r2] An element its surface shows or offers that is not drawn in its place is a fault
While an element is in a surface state of the surface of a place of a page and the place has a drawing that does not hold the element, if the person checks the page with the kind of the surface state, then the channels service shall fail the check, name the element and name the place.

### [r3] An element the channel says no role and name for is a fault
While a browser exists and an element is in a surface state of the surface of a place of a page and the place has no role that concerns the element, if the person checks the page with the kind of the surface state, then the channels service shall fail the check, name the element and name the place.

### [r4] A place that is not drawn is a fault
While a page exists and a browser exists and the page has a place that has no drawing, if the person checks the page, then the channels service shall fail the check and name the place.

### [r5] A page that does not exist is not checked
If the person checks a page that does not exist, then the channels service shall refuse the request and name the page.

### [r6] A page at an address that does not answer is not checked
If the person checks a page with an address whose reachability is `not reachable`, then the channels service shall refuse the request and name the address.

### [r7] A page is not checked where there is no browser
While no browser exists, if the person checks a page, then the channels service shall refuse the request, name a browser and name the browser package of the browser.

### [r8] A page of a channel that does not exist is not checked
If the person checks a page with a channel that does not exist, then the channels service shall refuse the request and name the channel.

### [r9] A place whose surface has no filled state is a fault when its page is checked as filled
While a page has a place and the surface of the place has no surface state whose kind is `filled`, if the person checks the page with the kind `filled`, then the channels service shall fail the check, name the kind and name the place.

### [r10] A place whose surface says its filled state does not apply is a fault when its page is checked as filled
While the surface of a place of a page has a surface state and every surface state of the surface whose kind is `filled` is `not applicable`, if the person checks the page with the kind `filled`, then the channels service shall fail the check, name the kind and name the place.

### [r11] A place whose surface has no empty state is a fault when its page is checked as empty
While a page has a place and the surface of the place has no surface state whose kind is `empty`, if the person checks the page with the kind `empty`, then the channels service shall fail the check, name the kind and name the place.

### [r12] A place whose surface says its empty state does not apply is a fault when its page is checked as empty
While the surface of a place of a page has a surface state and every surface state of the surface whose kind is `empty` is `not applicable`, if the person checks the page with the kind `empty`, then the channels service shall fail the check, name the kind and name the place.

### [r13] A place whose surface has no refused state is a fault when its page is checked as refused
While a page has a place and the surface of the place has no surface state whose kind is `refused`, if the person checks the page with the kind `refused`, then the channels service shall fail the check, name the kind and name the place.

### [r14] A place whose surface says its refused state does not apply is a fault when its page is checked as refused
While the surface of a place of a page has a surface state and every surface state of the surface whose kind is `refused` is `not applicable`, if the person checks the page with the kind `refused`, then the channels service shall fail the check, name the kind and name the place.

### [r15] A channel whose standing rules all hold on every page passes their check
When the person checks the standing rules of a channel, the channels service shall complete the request.

### [r17] An uncertain finding is returned apart and is no fault
While a page of a channel has a finding whose certainty is `uncertain`, when the person checks the standing rules of the channel, the channels service shall return the finding.

### [r19] A waiver that lets off nothing is reported as unused
While the registry of a channel holds a waiver that waives no finding, when the person checks the standing rules of the channel, the channels service shall name the waiver.

### [r20] The standing rules of a channel that does not exist are not checked
If the person checks the standing rules of a channel that does not exist, then the channels service shall refuse the request and name the channel.

### [r21] The standing rules of a channel with no registry are not checked
If the person checks the standing rules of a channel that has no registry, then the channels service shall refuse the request and name a registry.

### [r22] The standing rules of a channel with a page that does not answer are not checked
While a page of a channel has an address whose reachability is `not reachable`, if the person checks the standing rules of the channel, then the channels service shall refuse the request and name the address.

### [r23] The standing rules of a channel are not checked where there is no accessibility checker
While no accessibility checker exists, if the person checks the standing rules of a channel, then the channels service shall refuse the request and name an accessibility checker.

### [r24] A channel whose flows have no fault passes their check
When the person checks the flows of a channel, the channels service shall complete the request.

### [r25] A page of a flow that cannot be reached from its entry page is a fault
While a channel exists and a flow of the channel has a page that the flow does not reach, if the person checks the flows of the channel, then the channels service shall fail the check, name the flow and name the page.

### [r26] A page of a flow other than a done page with no step out is a dead end and a fault
While a channel exists and a flow of the channel has a page that the flow does not end at and no step of the flow leaves the page, if the person checks the flows of the channel, then the channels service shall fail the check, name the flow and name the page.

### [r27] A done page that cannot be reached from the entry page is a task that cannot be finished and a fault
While a channel exists and a flow of the channel ends at a page that the flow does not reach, if the person checks the flows of the channel, then the channels service shall fail the check, name the task of the flow and name the page.

### [r29] A step from a page the channel does not have is a fault
While a channel exists and a step of a flow of the channel leaves a page that the channel does not have, if the person checks the flows of the channel, then the channels service shall fail the check, name the step and name the page.

### [r30] A step to a page the channel does not have is a fault
While a channel exists and a step of a flow of the channel enters a page that the channel does not have, if the person checks the flows of the channel, then the channels service shall fail the check, name the step and name the page.

### [r31] The flows of a channel that does not exist are not checked
If the person checks the flows of a channel that does not exist, then the channels service shall refuse the request and name the channel.

### [r32] The flows of a channel with no flow are not checked
If the person checks the flows of a channel that has no flow, then the channels service shall refuse the request and name the channel.

### [r33] A page a flow reaches and from which no done page can be reached is a fault
While a channel exists and a flow of the channel reaches a page that the flow does not finish from and a step of the flow leaves the page, if the person checks the flows of the channel, then the channels service shall fail the check, name the flow and name the page.

### [r34] An uncertain finding in a frame of a page names the frame
While a page of a channel has a finding whose certainty is `uncertain` and the finding is in a frame, when the person checks the standing rules of the channel, the channels service shall return the finding and name the frame.

### [r35] A frame the accessibility checker cannot run in is an uncertain finding
While a page of a channel has a frame that no accessibility checker runs in, when the person checks the standing rules of the channel, the channels service shall return a finding whose certainty is `uncertain` and name the frame.

### [r36] A standing rule that was not run is named
While the registry of a channel holds a standing rule that no accessibility checker runs, when the person checks the standing rules of the channel, the channels service shall name the standing rule.

### [r37] A standing rule that was run and found nothing is returned as one that holds
While the registry of a channel holds a standing rule that an accessibility checker runs and no finding has the standing rule, when the person checks the standing rules of the channel, the channels service shall return the standing rule.

### [r38] The standing rules of a channel with no page are not checked
If the person checks the standing rules of a channel that has no page, then the channels service shall refuse the request and name the channel.

### [r43] A page of a flow whose surface does not exist is a fault
While a channel exists and a flow of the channel has a page and the page has a place whose surface does not exist, if the person checks the flows of the channel, then the channels service shall fail the check, name the surface and name the page.

### [r44] A page of a flow whose surface cannot be read is a fault
While a channel exists and a flow of the channel has a page and the page has a place and the surface of the place exists and the surface does not conform to the surface form, if the person checks the flows of the channel, then the channels service shall fail the check, name the surface and name the page.

### [r45] A step whose operation the page it leaves offers in no surface state that applies is a fault
While a channel exists and a step of a flow of the channel leaves a page and the step has an operation that no surface state of the surface of a place of the page whose applicability is `applicable` offers, if the person checks the flows of the channel, then the channels service shall fail the check, name the step and name the operation.

### [r47] A frame inside another frame that the accessibility checker cannot run in is named by its path
While a page of a channel has a frame and the page has another frame that is in the frame and no accessibility checker runs in the frame, when the person checks the standing rules of the channel, the channels service shall return a finding whose certainty is `uncertain` and name the path of the frame.

### [r46] A page at an address that answers and does not finish loading is not checked
If the person checks a page with an address whose reachability is `reachable` and whose loading is `not loaded`, then the channels service shall refuse the request, name the address, name the reachability of the address and name the loading of the address.

### [r51] The standing rules of a channel with a page that answers and does not finish loading are not checked
While a page of a channel has an address whose reachability is `reachable` and the loading of the address is `not loaded`, if the person checks the standing rules of the channel, then the channels service shall refuse the request, name the address, name the reachability of the address and name the loading of the address.

### [r48] A definite finding of a standing rule on a page that no waiver lets off is a fault, where every page is loaded
While an accessibility checker exists and a channel exists and the channel has a registry and no page of the channel has an address whose reachability is `not reachable` and no page of the channel has an address whose loading is `not loaded` and a page of the channel has a finding whose certainty is `definite` and no waiver waives the finding, if the person checks the standing rules of the channel, then the channels service shall fail the check, name the standing rule of the finding, name the page and name the finding.

### [r49] A waiver with no reason is a fault of the registry of a channel that has a page, where every page is loaded
While an accessibility checker exists and a channel exists and the channel has a page and no page of the channel has an address whose reachability is `not reachable` and no page of the channel has an address whose loading is `not loaded` and the registry of the channel holds a waiver that has no reason, if the person checks the standing rules of the channel, then the channels service shall fail the check and name the waiver.

### [r50] A definite finding in a frame of a page is a fault that names the frame, where every page is loaded
While an accessibility checker exists and a channel exists and the channel has a registry and no page of the channel has an address whose reachability is `not reachable` and no page of the channel has an address whose loading is `not loaded` and a page of the channel has a finding whose certainty is `definite` and the finding is in a frame and no waiver waives the finding, if the person checks the standing rules of the channel, then the channels service shall fail the check, name the finding and name the frame.

### [r52] A done page of a flow that has no place is a fault
While a channel exists and a flow of the channel ends at a page that the flow reaches and the page has no place, if the person checks the flows of the channel, then the channels service shall fail the check, name the flow and name the page.

