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
unbuilt: []
---

# Records

## Purpose
Reports and research kept beside the specification, filed with a title, a summary and what they are about; nothing of
the system cites one.

## Behaviour

### [r1] `work record` writes and commits a record
When the person files a record, the records service shall keep the record.

### [r2] `work record` refuses an `--about` that identifies nothing
If the person files a record with a text that does not conform to the node id form, then the records service shall refuse the request and name the text.

### [r3] `work record` keeps a record about an item or a batch
When the person files a record with a text that denotes an item, the records service shall keep the record that concerns the item.

### [r5] `work record` refuses an `--about` that denotes no node, item or batch
While a text denotes no node and the text denotes no item and the text denotes no batch, if the person files a record with the text, then the records service shall refuse the request and name the text.

### [r6] `work record` keeps a record about a batch
When the person files a record with a text that denotes a batch, the records service shall keep the record that concerns the batch.

### [r7] `work record --design` files a design in its folder
When the person files a design, the records service shall keep the design.

### [r4] `work record --plan` files a plan in the folder of its design
When the person files a plan with a design, the records service shall keep the plan and keep the design that holds the plan.

### [r8] `work record --plan` refuses a design that does not exist
If the person files a plan with a design that does not exist, then the records service shall refuse the request and name the design.

### [r9] `work observe` files an observation
When the person files an observation, the records service shall keep the observation.

### [r10] `work record` refuses a title too long for the record's file name
If the person files a record that exceeds the file name limit, then the records service shall refuse the request and name the record and the file name limit.

### [r11] `work record --design` refuses a title too long for the design's folder name
If the person files a design that exceeds the file name limit, then the records service shall refuse the request and name the design and the file name limit.
