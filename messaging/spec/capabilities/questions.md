---
id: capability/missingmass.io/shopsystem/messaging/questions
kind: capability
title: Questions
narrator: the person
group: service
module: conversations
specifies: service questions
language: codified-2
retired: []
unbuilt: [r1, r2, r3, r4, r5, r6, r7]
---

# Questions

## Purpose
A run's work asks a question in its conversation and waits on it: while the question waits the conversation needs input, what a participant writes to the conversation answers the question with who gave it and when, the answer resumes the run where it stopped, an answer given before the run waits is kept for it, and a question withdrawn lets the run go on with no answer.

## Behaviour
### [g1] A question asked in a conversation is kept in it and in the asker's run, waiting, and the conversation needs input
- [r1] When a node of a run asks a question in a conversation, the questions service shall keep the question in the conversation, keep the question in the run, set the status of the question to `waiting` and set the state of the conversation to `needs-input`.

### [g2] A conversation that holds a waiting question is shown with the question and its state
- [r2] While a conversation holds a question whose status is `waiting`, when the person opens the conversation in a mail client, the mail client service shall return the question and the state of the conversation.

### [g3] What a participant writes to a conversation with a waiting question answers it, kept with who gave it and when, and starts no run
- [r3] While a conversation holds a question whose status is `waiting`, when a participant writes a message in the conversation, the conversations service shall keep an answer to the question that has the participant, keep the date of the answer, set the status of the question to `answered`, set the state of the conversation to `taking-turns` and keep no run on the conversation.

### [g4] An answered question resumes its run where it stopped, with the answer
- [r4] While a run holds a question whose status is `answered`, when the watcher resumes the run, the runs service shall return the run state of the run and every answer to the question.

### [g5] A waiting question withdrawn by its asker is withdrawn and the conversation takes turns again
- [r5] While a conversation holds a question whose status is `waiting`, when a node withdraws the question, the questions service shall set the status of the question to `withdrawn` and set the state of the conversation to `taking-turns`.

### [g6] A run whose question is withdrawn resumes with no answer
- [r6] While a run holds a question whose status is `withdrawn`, when the watcher resumes the run, the runs service shall return the run state of the run and return no answer to the question.

### [g7] An answer given before the asker waits is kept and returned when it waits
- [r7] While a run is `running` and the run holds a question whose status is `answered`, when a node of the run waits on the question, the runs service shall return every answer to the question.

