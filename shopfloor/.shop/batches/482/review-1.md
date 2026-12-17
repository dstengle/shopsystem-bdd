---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-482/review-1
kind: review
batch: batch-482
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/527
head: 56500665531d98b67620ac644cdb610b424c1d05
range: cbda0498735d4d3727935e559239583494ab6cb2..56500665531d98b67620ac644cdb610b424c1d05
result: fix-now
---

# batch-482 review 1

## Verdict

The batch builds r47, r49, r50 and r51 of i1720. It also adds a tested questions adapter and the external dependency model. One finding must be fixed: when a design-decision names an unheld external dependency, the run asks the person and does not tell them. r48 says to tell them for every design-decision, and the batch's own lines contradict each other in that case. The other three findings are observations.

## Findings

### f1 Important fix now: r48 is not met when the design-decision names an unheld dependency, and the lines contradict each other there
- item: i1720
- where: shopfloor/plugin/scripts/context_run.py:137
r48 sets no condition. When the designers service returns a design-decision, the context service shall tell the person about the transaction. `_settled` only tells when `unheld` is empty. Otherwise it asks (r49) and never tells. The r49 scenario's Then handler goes further and asserts that the person is not told (`assert not any(c[0] == "tell" ...)` in `context_runs_handlers_then.py`), which r49 does not say. The changelog says "instead", but neither line says it.

The code cannot just tell as well as ask. r51 says a completed tell leads to a find with the designer's design-decision, and r50 says a completed ask leads to a find with the person's. In this state the lines ask for two finds from two different design-decisions. That leaves the behaviour of the most important case, the one the person must approve, to whatever the implementer guessed.

Fix on i1720's branch: retire r48 for a line that tells only when the design-decision names no external dependency the bounded context does not hold. Keep r49 as the only response in that state, regenerate the feature, and keep the code's "ask instead of tell" behaviour, so that the lines say what the code does.

### f2 Minor observation: a transaction's question threads are read as its slice's question threads
- item: -
- where: shopfloor/plugin/scripts/context_questions.py:51
Transaction ids are `<slice>-<n>`, for example `s1-1`. `asked` puts a transaction's question in `questions/s1-1-<n>`, the same `questions` folder `product_questions` uses for slice `s1`'s threads `s1-<n>`.

`product_questions.threads(root, "s1")` globs `s1-*/0001-question.json` and keys each thread by the text after the last `-`. That makes `s1-1-1` its thread 1, overwriting the dict entry of its own `s1-1`. So if slice `s1` is asked again while its transaction's design question is unanswered, `product_questions.asked` returns the transaction's thread as the slice's waiting question. The answer about the external dependency would then be kept as the slice's entry use case decision.

I checked `threads` and `asked` in `plugin/scripts/product_questions.py:22-44`. No path re-asks a slice while its transaction runs today, but nothing prevents one. Suggested fix: keep transaction threads in a folder or under a prefix of their own, for example `transaction-<id>-<n>`.

### f3 Minor observation: an answer that rejects the dependency still carries the designer's upstream use cases
- item: -
- where: shopfloor/plugin/scripts/context_questions.py:74
`ask_about_transaction` appends to the person's design-decision every upstream use case that the designer's design-decision names, whatever the person answered. Suppose the answer is "design it otherwise, without X". r50 still finds the use cases of the design the person turned down, and the shapers shape from the person's text, which no designer re-designs. No line says what an answer that rejects the design does. That is worth an item: send the run back to the designers with the person's answer.

### f4 Minor observation: a dependency the person accepted is not recorded as held, so every later design using it asks again
- item: -
- where: -
After the person accepts a design that adds `requests`, nothing adds it to the settings file's `[context] dependencies`. `context_dependencies.held` reads only that list. Every later transaction whose design names `requests` is put to the person again, and each of those runs waits. No line of i1720 asks for the bounded context to hold an accepted dependency, so it is outside this batch. It is worth an idea in the backlog, for example "a design-decision the person accepted makes the bounded context hold its external dependencies".
