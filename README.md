# OrangeHRM Test Automation Project

This project is a comprehensive test automation suite for the [OrangeHRM Open Source Demo](https://opensource-demo.orangehrmlive.com/) application. It is built using **Python**, **Selenium WebDriver**, and **pytest**, following the **Page Object Model (POM)** design pattern to ensure maintainability and scalability.

## 🚀 Features

- **Page Object Model (POM):** Clean separation between test logic and page-specific locators/actions.
- **Modular Structure:** Organized directory structure for pages, tests, and utilities.
- **Explicit Waits:** Robust synchronization using Selenium's `WebDriverWait`.
- **Comprehensive Test Coverage:**
  - **Login:** Valid/Invalid credentials, logout functionality.
  - **Dashboard:** Navigation and sidebar validation.
  - **PIM (Personnel Information Management):** Adding employees, searching, and validation.
  - **Recruitment:** Candidate management, including shortlisting and interview scheduling (In Progress).
- **Reporting:** Detailed HTML reports generated after each test run.

## 🛠️ Tech Stack

- **Language:** Python 3.x
- **Automation Tool:** Selenium WebDriver
- **Test Framework:** pytest
- **Reporting:** pytest-html
- **Design Pattern:** Page Object Model (POM)

## 📁 Project Structure

```text
OrangeHRM/
├── pages/                # Page Object classes
│   ├── base_page.py      # Common methods for all pages
│   ├── login_page.py     # Login page locators and actions
│   ├── dashboard_page.py # Dashboard navigation
│   ├── pim_page.py       # Employee management
│   └── recruitment_page.py # Candidate management
├── tests/                # Test cases
│   ├── test_login.py
│   ├── test_dashboard_navigation.py
│   ├── test_pim_employee_management.py
│   └── test_form_validations.py
├── utils/                # Configuration and helper functions
│   ├── config.py         # Global variables (URL, Timeout, Credentials)
│   └── helpers.py        # Reusable utility functions
├── conftest.py           # Pytest fixtures (browser setup/teardown)
├── pytest.ini            # Pytest configuration
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+ installed.
- Chrome Browser installed.
- ChromeDriver (managed automatically by most modern Selenium versions, or ensure it's in your PATH).

### Installation
1. **Clone the repository:**
   ```bash
   git clone https://github.com/mohsin-ishfaq/OrangeHRM-Project.git
   cd OrangeHRM
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 🧪 Running Tests

To run all tests and generate an HTML report:
```bash
pytest --html=tests/report.html --self-contained-html
```

To run a specific test file:
```bash
pytest tests/test_login.py
```

To run tests in headless mode (if configured in `conftest.py`):
```bash
pytest --headless
```

## 📝 Recruitment Process Workflow (Automated)
The recruitment automation follows this journey:
1. **Add Candidate:** Fills mandatory fields (First Name, Last Name, Email, Vacancy).
2. **Shortlist:** Navigates to the candidate profile and moves them to the 'Shortlisted' stage.
3. **Schedule Interview:** (Planned) Sets up interview details.
4. **Hire:** (Planned) Finalizes the recruitment process.

## 🤝 Contribution
Feel free to fork this project, submit PRs, or report issues!

---
**Author:** Mohsin Ishfaq
**Portfolio:** [Your Portfolio Link Here]
