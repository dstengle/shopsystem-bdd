# generated from spec/capabilities/questions.md by features generate; do not edit
Feature: Questions
  Narrator: the person

  @g1 @r1
  Scenario: A question asked in a conversation is kept in it and in the asker's run, waiting, and the conversation needs input
    Given a node n1
    And a run r1
    And the run r1 has the node n1
    And a question q1
    And a conversation c1
    When the node n1 asks the question q1 in the conversation c1
    Then the conversation c1 holds the question q1
    And the questions service keeps the question q1
    And the run r1 holds the question q1
    And the questions service sets the status of the question q1 to `waiting`
    And the questions service sets the state of the conversation c1 to `needs-input`

  @g2 @r2
  Scenario: A conversation that holds a waiting question is shown with the question and its state
    Given a question q1
    And the status of the question q1 is `waiting`
    And a conversation c1
    And the conversation c1 holds the question q1
    And a mail client m1
    When the person opens the conversation c1 in the mail client m1
    Then the mail client service returns the question q1
    And the mail client service returns the state of the conversation c1

  @g3 @r3
  Scenario: What a participant writes to a conversation with a waiting question answers it, kept with who gave it and when, and starts no run
    Given a question q1
    And the status of the question q1 is `waiting`
    And a conversation c1
    And the conversation c1 holds the question q1
    And a participant p1
    And a message m1
    And a run r1
    And the run r1 is on the conversation c1
    When the participant p1 writes the message m1 in the conversation c1
    Then the conversations service keeps the answer a1
    And the answer a1 is to the question q1
    And the answer a1 has the participant p1
    And the conversations service keeps the date d1
    And the answer a1 has the date d1
    And the conversations service sets the status of the question q1 to `answered`
    And the conversations service sets the state of the conversation c1 to `taking-turns`
    And the conversations service does not keep the run r1

  @g4 @r4
  Scenario: An answered question resumes its run where it stopped, with the answer
    Given a question q1
    And the status of the question q1 is `answered`
    And a run r1
    And the run r1 holds the question q1
    And a run state r2
    And the run r1 has the run state r2
    And an answer a1
    And the answer a1 is to the question q1
    And an answer a2
    And the answer a2 is to the question q1
    And an answer a3
    And the answer a3 is not to the question q1
    When the watcher resumes the run r1
    Then the runs service returns the run state r2
    And the runs service returns the answer a1
    And the runs service returns the answer a2
    And the runs service does not return the answer a3

  @g5 @r5
  Scenario: A waiting question withdrawn by its asker is withdrawn and the conversation takes turns again
    Given a question q1
    And the status of the question q1 is `waiting`
    And a conversation c1
    And the conversation c1 holds the question q1
    And a node n1
    When the node n1 withdraws the question q1
    Then the questions service sets the status of the question q1 to `withdrawn`
    And the questions service sets the state of the conversation c1 to `taking-turns`

  @g6 @r6
  Scenario: A run whose question is withdrawn resumes with no answer
    Given a question q1
    And the status of the question q1 is `withdrawn`
    And a run r1
    And the run r1 holds the question q1
    And a run state r2
    And the run r1 has the run state r2
    And an answer a1
    And the answer a1 is to the question q1
    When the watcher resumes the run r1
    Then the runs service returns the run state r2
    And the runs service does not return the answer a1

  @g7 @r7
  Scenario: An answer given before the asker waits is kept and returned when it waits
    Given a run r1
    And the status of the run r1 is `running`
    And a question q1
    And the status of the question q1 is `answered`
    And the run r1 holds the question q1
    And a node n1
    And the run r1 has the node n1
    And an answer a1
    And the answer a1 is to the question q1
    And an answer a2
    And the answer a2 is to the question q1
    And an answer a3
    And the answer a3 is not to the question q1
    When the node n1 waits on the question q1
    Then the runs service returns the answer a1
    And the runs service returns the answer a2
    And the runs service does not return the answer a3
