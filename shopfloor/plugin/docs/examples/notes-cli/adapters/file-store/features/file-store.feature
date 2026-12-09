# generated from spec/capabilities/file-store.md by features generate; do not edit
Feature: The file store
  Narrator: the notes service

  @g1 @r1
  Scenario: Storing a note reads the file and writes it whole
    Given a note n1
    When the notes service stores the note n1
    Then the note storage service reads the file f1
    And the note storage service writes the file f1

  @g2 @r2
  Scenario: A file written keeps every note
    Given a file f1
    And the note storage service writes the file f1
    And a note n1
    And a note n2
    When the file system completes the request to write the file f1
    Then the note storage service keeps the note n1
    And the note storage service keeps the note n2

  @g3 @r3
  Scenario: Fetching the notes reads the file
    When the notes service fetches the notes
    Then the note storage service reads the file f1

  @g4 @r4
  Scenario: A file read returns every note
    Given a file f1
    And the note storage service reads the file f1
    And a note n1
    And a note n2
    When the file system returns the request to read the file f1
    Then the note storage service returns the note n1
    And the note storage service returns the note n2

  @g5 @r5
  Scenario: A file the file system does not hold is no note
    Given a file f1
    And the note storage service reads the file f1
    When the file system refuses the request to read the file f1
    Then the note storage service does not return a note
