# QA Test Automation Framework

A professional Selenium Test Automation Framework developed using Python and PyTest following the Page Object Model (POM) design pattern.

---

## Features

- Selenium WebDriver
- Python
- PyTest
- Page Object Model (POM)
- Login Automation
- Invalid Login Validation
- Add Product to Cart
- Checkout Automation
- Logout Automation
- HTML Test Reports
- Screenshot Capture on Failure
- Logging Support
- Config File Support
- Driver Factory
- Reusable Base Page

---

## Tech Stack

- Python
- Selenium WebDriver
- PyTest
- ChromeDriver
- HTML Reports
- Git & GitHub

---

## Project Structure

```
QA_Test_Automation_Framework
│
├── config
├── locators
├── logs
├── pages
├── reports
├── screenshots
├── test_data
├── tests
├── utilities
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## Test Scenarios

✔ Valid Login

✔ Invalid Login

✔ Add Product to Cart

✔ Checkout Product

✔ Logout

---

## How to Run

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/QA_Test_Automation_Framework.git
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run Tests

```bash
pytest -v
```

Generate HTML Report

```bash
pytest --html=reports/report.html
```

---

## Test Report

HTML Report

```
reports/report.html
```

---

## Framework Highlights

- Modular Framework Design
- Reusable Components
- Clean Project Structure
- Easy Maintenance
- Scalable Automation Framework

---

## Future Enhancements

- Cross Browser Testing
- Parallel Execution
- Jenkins Integration
- Docker Integration
- Allure Reports
- Data Driven Testing using Excel
- CI/CD Pipeline

## 📊 Test Execution Report

The framework generates an HTML report after every test execution.

### Sample Report

![Test Report](assets/test-report.png)