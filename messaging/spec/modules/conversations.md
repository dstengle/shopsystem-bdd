---
id: module/missingmass.io/shopsystem/messaging/conversations
kind: module
imports: [shop-agent]
---

# Conversations

## Purpose

The person holds a conversation on one topic with an agent: starts it with a subject, writes in it and has the agent's answer kept in it, and lists and opens the conversations kept to carry one on where it stopped.

```model
actor the person kind of agent

service conversations
  operation start(subject)  outcomes: done → the conversation | refused: no subject
  operation write(conversation, message)  outcomes: done → the answer
  operation open(conversation)  outcomes: returned → the conversation
  operation list()  outcomes: returned → the conversations

object conversation kind of file
  relations: has → subject (one); holds → message (many)
  attributes: status: read | unread
  relations: has → last message (one, optional)
  attributes: progress: answering | idle
  relations: in → folder (one, optional)
  relations: has → first message (one)
  relations: with → participant (many)
  relations: has → branch (one)
  relations: holds → node response | run state (many)
  relations: holds → turn (many)
  relations: has → latest turn (many)
  relations: has → key outcome (many)
  relations: has → budget (one)
  attributes: state: needs-input | taking-turns
  relations: holds → question (many)

object subject kind of text

object message kind of text
  relations: after → message (one, optional)
  relations: contains → phrase (many)
  relations: holds → line break (many)

object answer kind of message
  relations: to → message (one)
  relations: has → participant (one); has → date (one)
  relations: to → question (one, optional)

service mail client service
  operation start(mail client)  outcomes: returned → the conversations
  operation start conversation(mail client, subject, participant)  outcomes: done → the conversation | refused: no subject
  operation write(mail client, message)  outcomes: done → the answer
  operation open(mail client, conversation)  outcomes: returned → the conversation
  operation answer(conversation, message)  outcomes: done → the answer
  operation fail(conversation, message)  outcomes: done
  operation file(mail client, conversation, folder)  outcomes: done | refused: no folder
  operation list(mail client, folder)  outcomes: returned → the conversations
  operation begin(mail client, new conversation)  outcomes: returned
  operation list folders(mail client)  outcomes: returned → the folders

object mail client kind of file
  relations: shows → conversation (one, optional)

object last message kind of message

actor the agent program kind of agent

object folder kind of text

object new conversation

object participant kind of agent
  relations: has → mailbox (one); has → repository (one); has → skill (many); has → directive (many)
  relations: has → registered repository (one, optional)

actor the shop kind of participant

actor the watcher kind of agent

object mailbox
  relations: holds → conversation (many)
  relations: holds → transaction (many)
  relations: holds → notice (many)
  relations: holds → subscription (many)

object run
  attributes: status: running | lost
  relations: on → conversation (one); in → repository (one); has → run state (one); has → log (one); has → effect (many)
  relations: holds → question (many)
  relations: in → context folder (one, optional)
  relations: in → registered repository (one, optional)

object run state

object log
  relations: holds → node response (many)

object node kind of agent
  relations: of → run (one); has → node response (many)

object node response kind of text

object effect
  attributes: status: pending | retired

object branch kind of text

object first message kind of message

object skill kind of text

object directive kind of text
  attributes: status: live | dropped

service runs
  operation start(conversation)  outcomes: done → the run | refused: running run
  operation read(message)  outcomes: returned → the message
  operation wait(question)  outcomes: returned → the answer
  operation resume(run)  outcomes: returned → the run state

object context kind of participant

object recipient kind of context

object work

object key kind of text

object transaction
  attributes: state: open | accepted | countered | delivered | withdrawn
  relations: serves → work (one)
  relations: has → key (one, optional)
  relations: has → recipient (one)
  relations: has → conversation (one)
  relations: holds → transaction message (many)

object transaction message kind of message
  attributes: type: opening | acceptance | counter-offer | delivery | withdrawal

service transactions
  operation open(work, recipient, key)  outcomes: done → the transaction | refused: no recipient
  operation accept(transaction)  outcomes: done | refused: transaction not open or countered
  operation counter(transaction, message)  outcomes: done | refused: transaction not open
  operation deliver(transaction, message)  outcomes: done | refused: transaction not accepted
  operation withdraw(transaction)  outcomes: done
  operation cancel(work)  outcomes: done
  operation list(work)  outcomes: returned → the transactions

object handoff
  relations: of → conversation (one); holds → first message (one); holds → turn (many); holds → partial work (many); holds → key outcome (many); references → message (many); fits → budget (one)

object turn kind of text
  attributes: status: ended | interrupted
  relations: has → partial work (one, optional)

object latest turn kind of turn

object partial work kind of text

object key outcome kind of text

object budget

object checkpoint
  relations: on → branch (one)

object commit
  relations: on → branch (one); holds → checkpoint (many)

object question kind of text
  attributes: status: waiting | answered | withdrawn

object date kind of text

service questions
  operation ask(conversation, question)  outcomes: done → the question
  operation withdraw(question)  outcomes: done

service notices
  operation announce(milestone, key)  outcomes: done
  operation subscribe(participant, milestone)  outcomes: done

object milestone
  attributes: type: slice-closed | batch-merged | pull-request-ready | transaction-answered | transaction-delivered

object notice kind of message
  relations: for → milestone (one); has → key (one, optional)

object subscription
  relations: to → milestone (one)

service threads
  operation list(participant)  outcomes: returned → the listing
  operation search(participant, subject, correspondent, phrase)  outcomes: returned → the conversations
  operation read(participant, conversation)  outcomes: returned → the conversation

object correspondent kind of participant

object phrase kind of text

object listing
  relations: of → participant (one); holds → conversation (many)

object agent run
  relations: in → repository (one, optional)
  relations: holds → message (one)
  relations: holds → handoff (one, optional)

object shop file kind of file
  relations: lists → bounded context (many); has → record context (one)

object record context kind of bounded context
  relations: has → context folder (one)

object context folder kind of file

object registered repository kind of file

object line break kind of text
```
