---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-389/review-1
kind: review
batch: batch-389
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/410
head: fdddc16c902b2b73675e6862b1bcc7ecbc2a7bd6
range: df1e736878f113485ec7aa3d3a791d85244ccef5..fdddc16c902b2b73675e6862b1bcc7ecbc2a7bd6
result: fix-now
---

# batch-389 review 1

## Verdict

The batch builds its seven requirement lines for the interpreter that runs `shop`. There is one finding to fix: `shop work batch start` decides whether LangGraph is installed with one interpreter and prints a command that runs with another. No test was removed or weakened, every check in the brief passed, and the size is under the limit.

## Findings

### f1 Important fix now: the driver is chosen by one interpreter and the instruction runs the graph with another
- item: i1548
- where: shopfloor/plugin/scripts/batch_instruction.py:58
`driver_setting.chosen` calls `graph_library.installed()`, which looks in `sys.executable`: its own packages, or the data directory's folder named by that interpreter's `sys.implementation.cache_tag`. The skill runs `python3 <scripts>/shop work batch start`, so that is the PATH's `python3`. The request this function then prints comes from `_graph_runner`, which uses `interpreter(root)`: the project's `.venv/bin/python` or `venv/bin/python` whenever one exists. The getting-started guide gives every project a virtualenv, so the two often differ.

They disagree in two ordinary cases:

- The virtualenv has another Python minor version than `python3`. `shop tools install`, run with `python3`, fills `langgraph-1.3.0-cpython-311`, while the printed command looks in, say, `langgraph-1.3.0-cpython-312`.
- The `python3` has LangGraph 1.3.0 in its own packages (`own()` is true), so `shop tools install` says "already installed" and fills no folder. The project's virtualenv has neither.

In both, `batch start` chooses `graph-runner` as if LangGraph were installed (r458), and the printed command is then refused by `graph_library.required` with `graph library missing`. That refusal tells the person to run `python3 .../shop tools install`, which answers "already installed", so following it never mends the fault. Every batch is refused this way until the session falls back by hand. r459's answer, the batch workflow with LangGraph and its version named, is never given. The reverse also happens: LangGraph is present for the virtualenv and missing for `python3`, and the batch workflow is chosen needlessly.

I read `batch_command.interpreter`, `_graph_runner`, `graph_library.own`, `home` and `required`, and `tools_grammar.install_command`. `shop` runs commands again with `sys.executable`, so nothing moves to the virtualenv on the way. The tests miss it because they patch `installed` and no test gives the project a virtualenv of its own.

Fix: make the choice, the install and the printed command use one interpreter. The simplest is for `_graph_runner` to name `sys.executable`, the interpreter that was just asked, in place of `interpreter(root) or "python3"`. Add a test with a project `.venv` whose interpreter is not the one running `shop`, asserting that the instruction's command names the interpreter `installed()` looked in.

### f2 Minor observation: the evaluation's refusal still gives a pip command
- item: i1547
- where: shopfloor/evals/attempt_graph.py:64
Just above this line, the refusal for a missing LangGraph still says `python3 -m pip install langgraph==1.3.0`. Every other refusal now names `shop tools install`, which puts the library in the folder that the new `reach()` call reads. On an externally managed interpreter the pip command is refused, while `shop tools install` would work. Naming `tools_grammar.install_command()` there would match the rest.

### f3 Minor drop: two spacing slips in the tests
- item: i1547
- where: shopfloor/tests/scripts/test_shop_run.py:163
The existing `test_claude_cli_contract.py::claude` entry lost the space after its colon, a change nothing needed. The new `analysis_tools_handlers_library.py` has `four =sys.modules`.
