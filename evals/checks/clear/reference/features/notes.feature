# generated from spec/capabilities/notes.md by features generate; do not edit
Feature: Notes
  Narrator: the person

  @g2 @r2
  Scenario: A note added without a title is refused
    When the person adds a note n1 without a title
    Then the notes service refuses this request
    And the notes service names the title

  @g4 @r4
  Scenario: Removing a note sets its status to removed
    Given a note n1
    When the person removes the note n1
    Then the notes service sets the status of the note n1 to `removed`

  @g5 @r5
  Scenario: A removed note is not removed again
    Given a note n1
    And the status of the note n1 is `removed`
    When the person removes the note n1
    Then the notes service refuses this request

  @g6 @r6
  Scenario: A note added with a title and a tag is stored
    Given a tag t1
    When the person adds a note n1 with a title and the tag t1
    Then the note n1 is under the tag t1
    And the notes service stores the note n1

  @g7 @r7
  Scenario: Listing the notes fetches them
    When the person lists the notes
    Then the notes service fetches the notes

  @g8 @r8
  Scenario: Removing a kept note stores it
    Given a note n1
    And the status of the note n1 is `kept`
    When the person removes the note n1
    Then the notes service stores the note n1

  @g9 @r9
  Scenario: A stored note is kept
    Given a note n1
    And the notes service stores the note n1
    When the note storage service completes the request to store the note n1
    Then the notes service keeps the note n1

  @g10 @r10
  Scenario: The fetched notes are returned
    Given the notes service fetches the notes
    And a note n1
    And a note n2
    When the note storage service returns the request to fetch the notes
    Then the notes service returns the note n1
    And the notes service returns the note n2

  @g11 @r11
  Scenario: Clearing the notes keeps the kept ones alone
    Given a note n1
    And the status of the note n1 is `kept`
    And a note n2
    And the status of the note n2 is `kept`
    And a note n3
    And the status of the note n3 is `removed`
    And a note n4
    And the status of the note n4 is `removed`
    When the person clears the notes
    Then the notes service keeps the note n1
    And the notes service keeps the note n2
    And the notes service does not keep the note n3
    And the notes service does not keep the note n4
