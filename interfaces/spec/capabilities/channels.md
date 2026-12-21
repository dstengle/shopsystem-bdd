---
id: capability/missingmass.io/shopsystem/interfaces/channels
kind: capability
title: Channels
narrator: the person
group: service
module: channels
specifies: service channels
language: codified-2
retired: []
unbuilt: [r9, r10, r11, r12, r13, r14]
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

