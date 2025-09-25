Feature: Automate video playback and control functions

  Background:
    Given I have opened the video platform

  Scenario Outline: Complete video platform automation workflow
    When I sign in to the platform with PIN "<pin>"
    When I navigate to the "All Titles" screen
    And I locate and click on "<project_name>"

    When I switch to the "<details_tab>" tab
    And I wait for <wait_time> seconds
    When I return to the "<videos_tab>" tab

    When I play the video
    And I wait for <playback_time> seconds
    Then I switch to frame
    Then I pause the video
    Then I click the continue watching button
    When I adjust the volume to <volume_level>%

    When I change video resolution to "<low_resolution>"
    And I change video resolution to "<high_resolution>"

    Then I pause the video
    And I click the Back button
    And I switch back to normal window
    Then I logout from the platform

    Examples:
      | pin      | project_name              | details_tab | videos_tab | wait_time | playback_time | volume_level | low_resolution | high_resolution |
      | WVMVHWBS | Test automation project   | Details     | Videos     | 7         | 10            | 50           | 480p           | 720p            |
