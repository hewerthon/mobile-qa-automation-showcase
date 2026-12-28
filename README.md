# Mobile QA Automation Framework

An end-to-end mobile test automation framework for Android and iOS, built with **Python, Pytest, Appium, and Selenium** and executed in **Azure Pipelines**. The tests demonstrate automated quality checks for a generic digital banking application, covering login, customer onboarding, payments and transfers, groups, and account settings.

This is a sanitized portfolio showcase. All client-specific identifiers have been replaced with generic names, and all test users, contact details, and banking data are synthetic.

## Architecture

```text
Azure Pipelines (Linux / Windows / macOS)
        |
        +--> Build or download Android / iOS application
        +--> Start Android emulators / iOS simulators and Appium servers
        |
        +--> Pytest + Selenium + Appium
                |
                +--> tests/conftest.py   Device fixtures, capabilities, reporting hooks
                +--> utilities/          Shared base classes and environment configuration
                +--> tests/Android/      Android end-to-end tests (UiAutomator2)
                +--> tests/iOS/          iOS end-to-end tests (XCUITest)
        |
        +--> HTML reports, failure screenshots, logs, and email summaries
```

### Repository structure

| Path | Description |
| --- | --- |
| `tests/Android/` | Android end-to-end tests organized by feature. |
| `tests/iOS/` | iOS end-to-end tests organized by feature. |
| `tests/*_suite_*.py` | Suite entry points that group tests by feature. |
| `tests/conftest.py` | Pytest fixtures for device setup, Appium sessions, screen recording, and failure screenshots. |
| `utilities/` | Shared test base classes, logging, and reset helpers. |
| `utilities/env_config.py` | Loads configuration from environment variables or a local `.env` file and fails when a required value is missing. |
| `azure-pipelines*.yml`, `run_*.yml` | Azure Pipelines definitions and reusable CI/CD templates. |
| `Dockerfile*`, `docker-compose.yml` | Container configurations for Appium, Android, and Selenium environments. |

## Test coverage

- **Login:** authentication, verification codes, and logout.
- **Onboarding:** account registration, foreign users, blocked users, and API-assisted identity verification.
- **Payments and transfers:** internal transfers, IBAN transfers, mobile payments, recurring transfers, bill splitting, and service payments.
- **Groups:** creating groups, changing categories, and adding members.
- **Settings:** contacts, profile changes, cards, statements, permissions, and notifications.

## Getting started

This framework uses legacy versions of Appium and its Python dependencies, pinned in `requirements.txt`. Use a compatible Python environment (the original setup used Python 3.7).

1. Install Python dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Install Appium and the platform tooling: Android SDK for Android, or Xcode on macOS for iOS.

3. Configure the required secrets:

```bash
cp .env.example .env
```

Fill in `.env` with values for your own test environment. Every supported variable is documented in `.env.example`.

4. Adapt the placeholder service URLs, application identifier (`com.example.mobilebank`), and UI locators to the application under test. Place your application build in `tests/app/` and set the device identifier in `tests/udid.txt` when testing iOS.

5. Start Appium, then run tests from the `tests` directory:

```bash
cd tests
mkdir -p Reports
python -m pytest Android/F1_Login/login_android_test.py -v --device android --html=Reports/android-report.html --self-contained-html
python -m pytest iOS/F1_Login/Login_00_test.py -v --device ios --html=Reports/ios-report.html --self-contained-html
```

## Continuous integration and delivery

Azure Pipelines orchestrates application builds, build distribution, emulator and simulator startup, test execution, and artifact publishing across Linux, Windows, and macOS agents. Reusable YAML templates keep platform-specific jobs consistent. Test results are published as HTML reports and can be emailed to configured recipients.

The mobile build distribution integration is represented by a generic distribution service. To run these pipelines, connect them to your own distribution provider and replace the generic distribution task with that provider's task.

## Secret management

- Credentials, tokens, PINs, and email addresses are read from environment variables.
- Locally, `python-dotenv` loads `.env`; variables already set in the environment take precedence.
- In CI, the same values are supplied through Azure Pipelines variables, with sensitive values stored as secrets.
- `.gitignore` excludes local environment files, credentials, reports, and binary artifacts. Only `.env.example`, containing placeholder values, is tracked.

## Original Repository / Technical Review

The original repository is [hewerthon/i9-automation](https://github.com/hewerthon/i9-automation). It is **private** and is linked here solely for technical analysis or review upon request. Access is granted only by the repository owner.

This repository is a sanitized, anonymized, public-ready showcase of that work. It contains no client data or credentials and starts from a fresh Git history.

## Resumo em português

Framework de automação de testes ponta a ponta para Android e iOS, desenvolvido em Python com Pytest, Appium e Selenium, e integrado ao Azure Pipelines. Os testes cobrem login, abertura de conta, pagamentos, transferências e configurações de um aplicativo bancário genérico. Os segredos são gerenciados por variáveis de ambiente. Este repositório é uma versão anonimizada para portfólio; o repositório original é privado e pode ser disponibilizado mediante solicitação para análise técnica.
