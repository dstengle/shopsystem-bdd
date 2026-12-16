# generated from spec/capabilities/note-storage.md by features generate; do not edit
Feature: Note storage
  Narrator: the notes service

  @g1 @r1
  Scenario: Storing a note keeps it
    Given a note n1
    When the notes service stores the note n1
    Then the note storage service keeps the note n1

  @g2 @r2
  Scenario: Fetching the notes returns every note
    Given a note n1
    And a note n2
    When the notes service fetches the notes
    Then the note storage service returns the note n1
    And the note storage service returns the note n2
