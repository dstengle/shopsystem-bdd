---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-480/review-1
kind: review
batch: batch-480
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/523
head: 77e4c1af8f282e667e72c797c89a1dfd4cdc1a6d
range: 9502bdf33d8590c8da046a153c364e46c40631c4..77e4c1af8f282e667e72c797c89a1dfd4cdc1a6d
result: fix-now
---

# batch-480 review 1

## Verdict

The batch builds both of i1695's lines. Under r162, an `involved` slice's run asks the person about the slice through the questions port before anything else happens. Under r163, the transaction opens with the slice's use case name and bounded context only after the questions service has completed. The scenarios are generated, the code map has its new row and every run passed. One finding is to fix: code that refuses the run when the questions port refuses, which no line asks for. The rest are hardening observations.

## Findings

### f1 Minor fix now: the run is refused when asking the person fails, a response no line of the batch asks for
- item: i1695
- where: shopfloor/plugin/scripts/product_run.py:92
`_asked` catches any `Refused` from `questions.ask_about_slice` and refuses the run again under its own wording. The new refusal names the slice, gives the reason `questions.ask about slice failed` and leaves the slice open:

```
    except Refused as why:
        raise Refused("{names}: the slice ends its run open, ...", reason="questions.ask about slice failed", names=["slice:%s" % ident]) from why
```

For the designers port, r161 asks for exactly this response. For the questions port no line does. r162 and r163 name only the ask and what follows once it completes. The model gives `questions.ask about slice` the single outcome `done → the design-decision`, with no failure. The docstring and the code map row both describe this refusal as behaviour ("a request that fails ending the run refused naming the slice"), but no requirement stands behind it, and no scenario checks it.

This is observable: an answer that `decision_write.write` refuses would change what the run's refusal names and its reason. One example is a slug already taken.

Fix: drop the `try/except` so the run does what the lines say, and take the docstring and code map wording with it. If a failed ask should refuse the run naming the slice, that case needs its own item with a line like r161 and a `fails` outcome on the operation.

### f2 Minor observation: the caller's wait is not used while waiting for the person's answer, and the module imports product_run back
- item: -
- where: shopfloor/plugin/scripts/product_questions.py:60
`product_run.run` takes `wait` from its caller, and its docstring says the wait is the caller's to give. `_asked`, however, calls `questions.ask_about_slice(root, ident, entry)` without it, so a real questions port always waits with `time.sleep`. The module docstring says "the caller's `wait` else `time.sleep`", but no caller ever passes one.

To get `poll`, `ask_about_slice` also imports `product_run` inside the function, which makes an import cycle (`product_run` imports `product_questions` at the top).

What I read: product_run.py:91 calls the port with three arguments, and product_questions.py:58-61 does the inline import and the sleep. Passing `wait` from `run` to the port, with the poll applied there, would remove both problems.

### f3 Minor observation: a malformed message in a question's thread crashes the run instead of refusing
- item: -
- where: shopfloor/plugin/scripts/product_questions.py:31
`_messages` runs `json.loads` on every `*.json` file in the thread, then reads each result with `m.get`. A truncated or non-JSON file, or a JSON value that is not an object, raises `JSONDecodeError` or `AttributeError` from inside the run's wait loop. Such a file could come from an adapter that writes in place rather than renaming, as the test's stand-in does.

A second problem: two runs of the same slice asking at once both pick the same `<slice>-<n>` thread, and the `open("x")` at line 50 raises `FileExistsError`.

No client does either today. What I read: lines 30-36 and 45-51 of the new file.

### f4 Minor observation: an answered question is asked again whenever the slice runs again
- item: -
- where: shopfloor/plugin/scripts/product_questions.py:41
`asked` reuses a thread only while its question is unanswered. Suppose an involved slice whose run ended refused (its transaction `countered`, say) is run again. The person is then asked a new question, `<slice>-<n+1>`, and a second design-decision is written, even though the first answer is already kept. No line says whether a rerun should ask again or reuse the kept answer. Reproduction: answer once, have the transaction countered, mark the slice again.
