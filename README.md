# 🛠 Selenium Automation Project

This project uses **Python** and **Selenium** for web automation, with **Pytest** as the test runner and **Allure** for
professional reporting.

---

## 📋 Prerequisites

Before running the scripts, ensure you have the following installed:

* **Python 3.8+**
* **Google Chrome / Firefox** (depending on your driver choice)
* **Allure Commandline** (to view reports)

## 🚀 Getting Started

### 1. Install Dependencies

It is recommended to use a virtual environment. Install the required packages using:

```shell
# Core automation tool
pip install selenium

# Test framework
pip install pytest

# Reporting tool integration
pip install allure-pytest
```

---

## 🧪 Running Tests

To execute tests and generate results for Allure, run:

```shell
# Run tests and save results to a folder named 'allure-results'
pytest --alluredir=allure-results
```

## 📊 Generating Reports
Once the tests finish, view the visual report:

```shell
allure serve allure-results
```

---

## 📂 Project Structure

```text
project/
│
├── tests/                 # Test cases organized by feature
│   └── conftest.py        # Fixture for structure
│   └── test_login.py      # Login functionality verification
│
├── pages/                 # Page Object Model (POM) layer
│   ├── base_page.py       # Core methods (waits, redirects)
│   ├── login_page.py      # Specific elements & actions for Login
│   └── action_bot.py      # Wrapper for complex actions (drag-drop, hover)
│
├── utils/                 # Support utilities
│   ├── chrome_driver.py   # Chrome-specific configuration
│   ├── firefox_driver.py  # Firefox-specific configuration
│   └── constants.py       # Global constants (URLs, Timeouts, Credentials)
│
└── pytest.ini             # Pytest configuration (markers, log levels)
```