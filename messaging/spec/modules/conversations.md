---
id: module/missingmass.io/shopsystem/messaging/conversations
kind: module
imports: []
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

object subject kind of text

object message kind of text
  relations: after → message (one, optional)

object answer kind of message
  relations: to → message (one)

service mail client service
  operation start(mail client)  outcomes: returned → the conversations
  operation start conversation(mail client, subject)  outcomes: done → the conversation | refused: no subject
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
```
