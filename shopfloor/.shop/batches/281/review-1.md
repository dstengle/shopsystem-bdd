---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-281/review-1
kind: review
batch: batch-281
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/303
head: bf85c52fc99c9f69c83ed8ab1949b404c370ef76
range: 54e805dfeb1367739eb59a12ef54f94934d18f58..bf85c52fc99c9f69c83ed8ab1949b404c370ef76
result: clean
---

# batch-281 review 1

## Verdict

The batch builds all three items: i1230 (parsing#r49, r50; checking#r195, r196), i1235 (review-guarantees#r14) and i1236 (parsing#r51, which retires r48 with its id in `retired:`). Every check the brief ran passed, at the base and at `Head:`. The code map is updated, no file passes 300 lines and the change is under the size limit. One drop: the construct catalogue's Form and Purpose for `response-request` were not widened.

## Findings

### f1 Minor drop: the response-request construct's Form and Purpose still name only the form with parameters
- item: i1230
- where: plugin/scripts/model_constructs_table.py:1254
The construct's label now says a response's request may be said with its parameters or with none. Its Form (`<doer> shall <operation verb> <np> with the <parameter> <value>`) and its Purpose in `plugin/grammar/constructs.md` ("Lets a response make a request of an operation with its parameters") still describe only the form with parameters. It is harmless, since the catalogue checks pass and no line reads the Form. Fix: when the entry is next touched, widen the Form to show that `with the <parameter> <value>` is optional and reword the Purpose to match.
