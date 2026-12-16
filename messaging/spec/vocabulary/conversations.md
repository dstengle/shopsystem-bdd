---
id: vocabulary/missingmass.io/shopsystem/messaging/conversations
kind: vocabulary
module: conversations
---

# The words of conversations

## Terms

- **the person** (proper noun) → actor the person. The human who holds a conversation on one topic with an agent.
- **the conversations service** (proper noun) → service conversations. What answers the person's requests about conversations.
- **conversation** (noun) → object conversation. The messages written on one topic, kept in the order written.
- **subject** (noun) → object subject. The topic a conversation is started with.
- **message** (noun) → object message. One text written in a conversation.
- **answer** (noun) → object answer. The message an agent given the whole conversation writes back to a message.
- **start** (verb, action) → operation conversations.start. Forms: starts, started. Redefines: request. Frame: the person starts <conversation>.
- **write** (verb, action) → operation conversations.write. Forms: writes, written. Frame: <actor> writes <message> in <conversation>.
- **open** (verb, action) → operation conversations.open. Forms: opens, opened. Frame: <actor> opens <conversation>.
- **list** (verb, action) → operation conversations.list. Forms: lists, listed. Frame: <actor> lists the conversations.
- **follow** (verb, state) → relation message.after. Forms: follows, followed. Frame: <message> follows <message>.
- **the mail client service** (proper noun) → service mail client service. What answers the requests the person makes in a mail client.
- **mail client** (noun) → object mail client. The text interface, shaped like a mail client, that the person starts to hold conversations in.
- **start** (verb, action) → operation mail client service.start. Forms: starts, started. Redefines: request. Frame: the person starts <mail client>.
- **start** (verb, action) → operation mail client service.start conversation. Forms: starts, started. Redefines: request. Frame: the person starts <conversation> in <mail client>.
- **write** (verb, action) → operation mail client service.write. Forms: writes, written. Frame: <actor> writes <message> in <mail client>.
- **open** (verb, action) → operation mail client service.open. Forms: opens, opened. Frame: <actor> opens <conversation> in <mail client>.
- **show** (verb, state) → relation mail client.shows. Forms: shows, shown. Frame: <mail client> shows <conversation>.
- **status** (attribute) → attribute conversation.status. Whether the person has read the last answer kept in a conversation.
- **read** (adjective) → value conversation.status read. The person has opened the conversation since its last answer was kept.
- **unread** (adjective) → value conversation.status unread. An answer was kept in the conversation while the person was not showing it.
- **last message** (noun) → object last message. The message written last in a conversation.
- **answer** (verb, action) → operation mail client service.answer. Forms: answers, answered. Frame: <actor> answers <message> in <conversation>.
- **progress** (attribute) → attribute conversation.progress. Whether an agent is writing the answer to the last message of a conversation.
- **answering** (noun) → value conversation.progress answering. An agent is writing the answer to the last message of the conversation, which is on its way.
- **idle** (noun) → value conversation.progress idle. No answer is on its way in the conversation.
- **fail** (verb, action) → operation mail client service.fail. Forms: fails, failed. Redefines: request. Frame: <actor> fails on <message> in <conversation>.
- **the agent program** (proper noun) → actor the agent program. The program the mail client gives a whole conversation to and that writes its answer.
- **folder** (noun) → object folder. A name the person files conversations under, to keep them apart from the conversations filed under another name.
- **file** (verb, action) → operation mail client service.file. Forms: files, filed. Frame: <actor> files <conversation> in <mail client>.
- **list** (verb, action) → operation mail client service.list. Forms: lists, listed. Frame: <actor> lists the conversations in <mail client>.
- **new conversation** (noun) → object new conversation. A conversation the person has asked the mail client for and given no subject yet.
- **start** (verb, action) → operation mail client service.begin. The person asks the mail client for an empty conversation to give a subject to. Forms: starts, started. Redefines: request. Frame: the person starts <new conversation> in <mail client>.
- **list** (verb, action) → operation mail client service.list folders. The person asks the mail client for the folders the conversations kept are filed in. Forms: lists, listed. Frame: <actor> lists the folders in <mail client>.
