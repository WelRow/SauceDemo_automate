# 🧪 SauceDemo E2E Automation Framework

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Selenium](https://img.shields.io/badge/Selenium-WebDriver-43B02A?style=for-the-badge&logo=selenium)
![Pytest](https://img.shields.io/badge/Pytest-Framework-0A9EDC?style=for-the-badge&logo=pytest)

## 📖 Overview

This repository contains a robust End-to-End (E2E) automated testing framework built for the [SauceDemo](https://www.saucedemo.com/) e-commerce sandbox.

The project demonstrates a professional approach to test automation using the **Page Object Model (POM)** design pattern, ensuring strict separation between test logic and page interactions. It covers critical flows including authentication, inventory management, and the full checkout process.

## 🏗️ Architecture & Design Patterns

### 1. Page Object Model (POM)
I implemented POM to reduce code duplication and improve maintainability. Each web page is represented by a dedicated Python class (e.g., `LoginAuto`, `InventoryAuto`), which encapsulates all locators and interaction methods for that page.

### 2. Pytest Fixtures (`conftest.py`)
Browser lifecycle management is handled via a centralized `conftest.py`. This utilizes Pytest **fixtures** to automatically spin up the WebDriver before tests and tear it down afterwards, ensuring a clean state for every test execution.

### 3. Modular Test Structure
Tests are separated into domain-specific files (`test_login.py`, `test_checkout.py`) to allow for granular execution and better organization.

## 📂 Project Structure

```text
├── checkout.py         # Page Object: Checkout interactions
├── inventory.py        # Page Object: Inventory/Cart interactions
├── login.py            # Page Object: Authentication interactions
├── conftest.py         # Global Pytest Fixtures (Driver Setup/Teardown)
├── test_checkout.py    # Tests: End-to-End Checkout Flow
├── test_inventory.py   # Tests: Cart & Product Management
├── test_login.py       # Tests: Authentication Scenarios (Happy/Negative)
└── README.md           # Documentation
