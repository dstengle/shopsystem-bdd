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
- **participant** (noun) → object participant. One who holds conversations and has a mailbox, the person or a shop.
- **the shop** (proper noun) → actor the shop. The shop the person writes to, whose agent answers in the shop's repository with its skills and the person's live directives.
- **the watcher** (proper noun) → actor the watcher. What notices a message that no answer follows in a conversation and starts a run on the conversation.
- **mailbox** (noun) → object mailbox. Where the conversations of one participant are kept, a folder for each conversation and a file for each message.
- **run** (noun) → object run. One run of a graph that takes a conversation forward and keeps its own state while it runs.
- **run state** (noun) → object run state. What a run keeps of where it stands while it runs, its own and lost with its host.
- **log** (noun) → object log. The telemetry a run writes of its steps and its nodes' responses, summed over time and then dropped.
- **node** (noun) → object node. One step of a run's graph that answers, whatever agent program its adapter uses.
- **node response** (noun) → object node response. What a node gives back to its run, telemetry and never a message.
- **effect** (noun) → object effect. A change a run makes outside its conversation.
- **branch** (noun) → object branch. The git branch the work of a conversation is done on.
- **first message** (noun) → object first message. The message a conversation was started with.
- **skill** (noun) → object skill. A skill of a shop that its agent works with.
- **directive** (noun) → object directive. A short-term direction the person gave a shop.
- **status** (attribute) → attribute run.status. Whether a run is running or its state is lost.
- **running** (adjective) → value run.status running. The run is taking its conversation forward and holds its state.
- **lost** (adjective) → value run.status lost. The run's state is gone, its host killed, restarted or gone.
- **status** (attribute) → attribute effect.status. Whether an effect of a run still stands or is retired.
- **pending** (adjective) → value effect.status pending. The effect stands and may be carried out.
- **retired** (adjective) → value effect.status retired. The effect is retired and never replayed.
- **status** (attribute) → attribute directive.status. Whether a directive is live or dropped.
- **live** (adjective) → value directive.status live. The directive is shown to every session.
- **dropped** (adjective) → value directive.status dropped. The directive is no longer shown.
- **the runs service** (proper noun) → service runs. What starts the runs that take conversations forward and keeps their logs.
- **start** (verb, action) → operation runs.start. Forms: starts, started. Redefines: request. Frame: <actor> starts a run on <conversation>.
