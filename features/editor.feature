Feature: Monaco editor editing
  Scenario: Insert JSON into editor-1
    Given I open the Monaco editor page
    When I insert the following text into editor "editor-1":
      """
      "test": "foo"
      """
    Then editor "editor-1" should contain:
      """
      "test": "foo"
      """
