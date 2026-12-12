# written by hand from the Claude CLI's contract, provider/missingmass.io/shopsystem/claude-cli/2.1.340/contract.toml
# (print#r1-r3, r5-r10), and run against the installed claude by tests/scripts/test_claude_cli_contract.py, marked provider
# (decision 0187's third rule): skipped where no claude is installed or it has no credentials
Feature: The Claude CLI as the LangGraph adapter prompts a plugin agent
  A plugin agent is prompted as the adapter prompts it: claude -p <prompt> --output-format stream-json --verbose
  --setting-sources '' --plugin-dir <plugin> --agent <agent>, with --permission-mode and --allowedTools where the
  request grants them, and, where a scenario says so, every hook of the plugin disabled with
  --settings={"disableAllHooks": true}, or its reply held to the reply schema of a build with --json-schema.

  @r1 @r3
  Scenario: A plugin agent prompted replies one final result with its reply, that it is no error and its cost
    Given a plugin agent
    When the client prompts the plugin agent to "Reply with the word ok."
    Then the Claude CLI prints one final result
    And the final result's is_error is false
    And the final result's result is the plugin agent's reply
    And the final result's total_cost_usd is a number
    And the Claude CLI exits 0

  @r1 @r3
  Scenario: A run that ends in an error is a final result whose is_error is true
    Given a plugin agent
    When the client prompts the plugin agent to "Reply with the word ok." on the model "claude-no-such-model"
    Then the Claude CLI prints one final result
    And the final result's is_error is true
    And the final result's total_cost_usd is a number

  @r2
  Scenario: A tool not in the allowed tools is denied, the run exiting 0 with no error though its work is not done
    Given a plugin agent
    When the client prompts the plugin agent to "Run the shell command: touch made.txt" with the permission mode "dontAsk" and the allowed tools "Bash(echo:*)"
    Then the file "made.txt" is not made
    And the final result's permission_denials name the tool "Bash"
    And the final result's is_error is false
    And the Claude CLI exits 0

  @r2
  Scenario: A tool in the allowed tools is allowed with the setting sources empty
    Given a plugin agent
    When the client prompts the plugin agent to "Run the shell command: touch made.txt" with the permission mode "dontAsk" and the allowed tools "Bash(touch:*)"
    Then the file "made.txt" is made
    And the final result's permission_denials are none
    And the final result's is_error is false

  @r5
  Scenario: A plugin agent prompted with every hook disabled runs no hook of its plugin, the plugin's agents still loaded
    Given a plugin agent whose plugin has a session-start hook that makes the file "hooked.txt"
    When the client prompts the plugin agent to "Reply with the word ok." with every hook disabled
    Then the file "hooked.txt" is not made
    And the Claude CLI's session names the plugin agent among its agents
    And the final result's result is the plugin agent's reply
    And the final result's is_error is false

  @r5
  Scenario: A plugin's session-start hook runs when the hooks are not disabled
    Given a plugin agent whose plugin has a session-start hook that makes the file "hooked.txt"
    When the client prompts the plugin agent to "Reply with the word ok."
    Then the file "hooked.txt" is made

  @r6
  Scenario: A final result names its session, the tokens the run used and each tool call denied
    Given a plugin agent
    When the client prompts the plugin agent to "Run the shell command: touch made.txt" with the permission mode "dontAsk" and the allowed tools "Bash(echo:*)"
    Then the final result's session_id is a text
    And the final result's usage gives the number of its "input_tokens"
    And the final result's usage gives the number of its "output_tokens"
    And the final result's usage gives the number of its "cache_read_input_tokens"
    And the final result's usage gives the number of its "cache_creation_input_tokens"
    And the final result's permission_denials give the input of the tool "Bash"

  @r7
  Scenario: A plugin agent prompted with a session id runs in the session of that id, its transcript named by it
    Given a plugin agent
    When the client prompts the plugin agent to "Reply with the word ok." with a session id
    Then the final result's session_id is the session id given
    And the transcript of the session id given is kept
    And the final result's is_error is false

  @r10
  Scenario: A plugin agent prompted to resume its session goes on in it, with the turns before it
    Given a plugin agent
    When the client prompts the plugin agent to "Remember the word marigold. Reply with the word ok." with a session id
    And the client prompts the plugin agent to resume that session and "Reply with the word you were asked to remember."
    Then the final result's session_id is the session id given
    And the final result's result holds "marigold"
    And the final result's is_error is false

  @r8
  Scenario: A plugin agent held to a reply schema replies an object that conforms to it, its prose in the events before
    Given a plugin agent whose tools are "Read, StructuredOutput"
    When the client prompts the plugin agent to "Read the file note.txt, which is not there. Write as text, for the person to read: All is well. Then give your outcome: done." with a reply schema
    Then the final result's structured_output conforms to the reply schema
    And the final result's result is the text of its structured_output
    And the plugin agent's prose "All is well" is in the events before the final result
    And the final result's is_error is false

  @r9
  Scenario: A plugin agent whose tools leave StructuredOutput out is held to no reply schema, with no word of it
    Given a plugin agent whose tools are "Read"
    When the client prompts the plugin agent to "Write the sentence: All is well. Then give your outcome: done." with a reply schema
    Then the final result has no structured_output
    And the final result's is_error is false
    And the Claude CLI exits 0
