#Video Automation Testing
A Python-based automated testing framework for video applications using Selenium WebDriver and pytest-bdd for behavior-driven development.

Overview:
This project provides automated testing capabilities for video applications with PIN-based authentication. It uses the Page Object Model pattern for better maintainability and includes comprehensive logging for debugging and monitoring.

Features:
Behavior-Driven Development (BDD): Uses pytest-bdd for scenario-based testing
Page Object Model: Organized code structure for better maintainability
Comprehensive Logging: Detailed logging with timestamps and log levels
Cross-browser Support: Chrome WebDriver with configurable options
Robust Error Handling: TimeoutException handling for reliable test execution
Flexible Configuration: Customizable browser settings and wait times

Prerequisites:
Python 3.7+
Chrome browser
ChromeDriver (automatically managed if using webdriver-manager)
selenium>=4.0.0
pytest>=7.0.0
pytest-bdd>=6.0.0
webdriver-manager>=3.8.0

Running Tests
pytest -v

