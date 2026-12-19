# Playwright Automation Framework using Python

## Project Overview

This project is an automated testing framework developed using **Python and Playwright** to automate web application test scenarios on the Test Automation Practice website.

The framework follows the **Page Object Model (POM)** design pattern to improve code reusability, readability, and maintainability.

## Technologies Used

- Python
- Playwright
- Visual Studio Code
- Git and GitHub
- Page Object Model (POM)

## Application Under Test

https://testautomationpractice.blogspot.com/

## Project Structure

```text
playwright-testautomation-framework/
│
├── .gitignore
├── main.py
├── browser_setup.py
│
└── pages/
    ├── __init__.py
    ├── practice_page.py
    └── tests/
        └── test_practice.py
```

## Test Scenarios Covered

1. Browser launch and close
2. Text box input fields
3. Radio button selection
4. Checkbox selection
5. Dropdown handling
6. Date Picker 1
7. Date Picker 2
8. Date range picker
9. Test verification using assertions

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Mahalakshmichowdary1307/playwright-testautomation-framework.git
```

### 2. Navigate to the project folder

```bash
cd playwright-testautomation-framework
```

### 3. Install Playwright

```bash
pip install playwright
```

### 4. Install the browser

```bash
playwright install chromium
```

## How to Execute the Project

Run the following command from the project directory:

```bash
python main.py
```

The browser will launch, execute the automation scenarios, verify the results, and close after execution.

## Key Features

- Page Object Model implementation
- Reusable functions and classes
- Browser setup and teardown
- Automated form interactions
- Dropdown and date picker automation
- Assertion-based verification

## Author

Mahalakshmi

## GitHub Repository

https://github.com/Mahalakshmichowdary1307/playwright-testautomation-framework