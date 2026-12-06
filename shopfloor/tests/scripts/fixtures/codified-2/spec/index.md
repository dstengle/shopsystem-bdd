---
id: bounded-context/example.org/fixture/codified-2
kind: bounded-context
title: The smallest codified-2 context
language: codified-2
imports: [cli]
---

# The smallest codified-2 context

The words grammar 4's tests parse in (the CNL 4 design, I7a): the CLI pack imported, and a few words of its own. The
scenario worlds copy it (tests/scenarios/codified2_world.py), and grammar/corpus/core-4.txt is parsed in it. It is
not this repository's spec. Its rows give grammar 4's noun phrases (I8): of, its, has, holds, compounds.

## Relations

| from | word | to | cardinality |
|---|---|---|---|
| worktree | of | session | one |
| file | in | worktree | one |
| layout | of | worktree | one |
| line | of | stage |  |
| push | of | command | one |

## Glossary

- **the person** (proper noun): the human who runs the tools. Kind of: agent.
- **`work`** (proper noun): the tool of the backlog. Kind of: tool.
- **the stage form** (artifact): the fields a file of a stage holds, and their order. Schema: markdown frontmatter, `docs/stage.md`.
- **session** (noun): an agent that runs in a terminal. Kind of: agent.
- **file** (noun): a file of a repository.
- **stage** (noun): a step of a piece of work.
- **line** (noun): a sentence a stage is to meet.
- **worktree** (noun): a checkout a session works in.
- **layout** (artifact): the files a worktree is to hold, and where each is.
- **status** (attribute of stage): Values (adjective): `open`, `done`.
- **tier** (attribute of stage): what checks a stage. Values (noun): `check`, `review`.
- **write** (verb, action): an agent puts text into a file. Forms: writes, written. Frame: agent writes file.
- **end** (verb, action): an agent stops a stage. Frame: agent ends stage.
- **follow** (verb, state): an agent keeps track of a stage. Frame: agent follows stage.
- **give** (verb, action): an agent hands a file to an agent. Frame: agent gives file to agent.
- **version** (attribute of file): the release a file was written for. Values (noun): `1.0.0`, `2.0.0`, `2.5.0`. Order: by number.
- **priority** (attribute of stage): how soon a stage is to be ended. Values (adjective): `low`, `high`, `urgent`. Order: as listed.
- **push** (noun): the commits a command sends to a remote.
- **commit** (noun): a change a command records in a repository. This: the commit the run makes.
- **make** (verb, state): a command has brought a commit about. Frame: command makes commit.
- **outcome** (attribute of line): what became of a line. Values (adjective): `proposed`, `accepted`, `refused`, `withdrawn`.
- **cover** (verb, state): a thing answers for a line. Forms: covers, covered. Frame: file covers line. Frame: stage covers line.
