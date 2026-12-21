---
id: vocabulary/missingmass.io/shopsystem/interfaces/channels
kind: vocabulary
module: channels
---

# The words of channels

## Terms

- **the channels service** (proper noun) → service channels. What checks a page as a browser draws it against what the surface in each of its places says it shows and offers.
- **check** (verb, action) → operation channels.check. Compare the drawing of a page with what the surface in each of its places shows and offers in the surface states of one kind, giving each fault. Forms: checks, checked. Redefines: request. Frame: <actor> checks <page>.
- **channel** (noun) → object channel. What an interface is given through, such as the web, which says for each of its pages the surface that fills each place and the role and name by which each element of the surface is found there.
- **channel name** (noun) → object channel name. What a channel is called.
- **page** (noun) → object page. What a channel gives as a whole, made of places and served at an address.
- **place** (noun) → object place. A part of a page that one surface fills.
- **element** (noun) → object element. An object or an attribute a surface state shows, or an operation it offers.
- **role** (noun) → object role. What the accessibility tree calls the kind of thing an element is drawn as, said by a channel with the accessible name by which the element is found in its place.
- **accessible name** (noun) → object accessible name. The name the accessibility tree gives a thing drawn, said by a channel exactly or as a pattern.
- **drawing** (noun) → object drawing. A page, or a place of it, as a browser draws it, read as its accessibility tree of roles and names, never as pixels.
- **address** (noun) → object address. Where a page is served.
- **reachability** (attribute) → attribute address.reachability. Whether an address answers.
- **reachable** (adjective) → value address.reachability reachable. Said of an address that answers.
- **not reachable** (adjective) → value address.reachability not reachable. Said of an address that does not answer.
- **browser** (noun) → object browser. What draws a page, reached through a driven port.
- **browser package** (noun) → object browser package. What installs a browser on a machine that has none.
- **concern** (verb, state) → relation role.concerns. A role is the one by which an element is found. Forms: concerns, concerned. Frame: <role> concerns <element>.
- **check** (verb, action) → operation channels.check rules. Run every standing rule a channel's registry holds on every page of the channel, each page drawn at its address, giving each fault and each uncertain finding. Forms: checks, checked. Redefines: request. Frame: <actor> checks the standing rules of <channel>.
- **registry** (noun) → object registry. Where a channel keeps its standing rules and their waivers, naming each rule pack it takes rules from and the rules of it it holds.
- **standing rule** (noun) → object standing rule. A rule of a channel that holds on every page of it, with its id, what it holds of a page, and where it came from.
- **remark** (noun) → object remark. What the person said that a standing rule came from, kept as its quote.
- **rule pack** (noun) → object rule pack. A set of rules from a checker, such as the accessibility rules of axe-core, from which a registry takes the rules it names.
- **waiver** (noun) → object waiver. What lets one standing rule off one page, with its reason.
- **waive** (verb, state) → relation waiver.waives. A waiver lets off a finding of its standing rule on its page. Forms: waives, waived. Frame: <waiver> waives <finding>.
- **finding** (noun) → object finding. What a standing rule found on a page that does not hold of it.
- **certainty** (attribute) → attribute finding.certainty. Whether the checker is sure of a finding.
- **definite** (adjective) → value finding.certainty definite. Said of a finding the checker is sure of.
- **uncertain** (adjective) → value finding.certainty uncertain. Said of a finding the checker marks as needing review.
- **accessibility checker** (noun) → object accessibility checker. What runs the accessibility rules of a rule pack on a page as a browser draws it, reached through a driven port of its own.
