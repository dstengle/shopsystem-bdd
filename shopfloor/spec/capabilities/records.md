---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/records
kind: capability
title: Records
narrator: the person
group: service
module: specification
specifies: service records
language: codified-2
retired: []
unbuilt: [r10, r11]
---

# Records

## Purpose
Reports and research kept beside the specification, filed with a title, a summary and what they are about; nothing of
the system cites one.

## Behaviour

### [g1] `work record` writes and commits a record
- [r1] When the person files a record, the records service shall keep the record.

### [g2] `work record` refuses an `--about` that identifies nothing
- [r2] If the person files a record with a text that does not conform to the node id form, then the records service
  shall refuse the request and name the text.

### [g3] `work record` keeps a record about an item or a batch
- [r3] When the person files a record with a text that denotes an item, the records service shall keep the record that concerns the item.

### [g4] `work record` refuses an `--about` that denotes no node, item or batch
- [r5] While a text denotes no node and the text denotes no item and the text denotes no batch, if the person files a record with the text, then the records service shall refuse the request and name the text.

### [g5] `work record` keeps a record about a batch
- [r6] When the person files a record with a text that denotes a batch, the records service shall keep the record that concerns the batch.

### [g7] `work record --design` files a design in its folder
- [r7] When the person files a design, the records service shall keep the design.

### [g8] `work record --plan` files a plan in the folder of its design
- [r4] When the person files a plan with a design, the records service shall keep the plan and keep the design that holds the plan.

### [g9] `work record --plan` refuses a design that does not exist
- [r8] If the person files a plan with a design that does not exist, then the records service shall refuse the request and name the design.

### [g6] `work observe` files an observation
- [r9] When the person files an observation, the records service shall keep the observation.

### [g10] `work record` refuses a title too long for the record's file name
- [r10] If the person files a record that exceeds the file name limit, then the records service shall refuse the request and name the record and the file name limit.

### [g11] `work record --design` refuses a title too long for the design's folder name
- [r11] If the person files a design that exceeds the file name limit, then the records service shall refuse the request and name the design and the file name limit.

