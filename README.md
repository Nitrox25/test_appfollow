# AppFollow QA Automation Assignment

## Critical Scenario

An authenticated user adds a public Google Play app to their AppFollow workspace and sees it in My apps.

## Why This Is Critical

Adding an app is the prerequisite for receiving app-store data and using AppFollow's monitoring features. If a user cannot find and track an app, the workspace has no data to analyze, so the core value of the product is unavailable.

## Stack

- Python 3.10+
- Playwright
- pytest
- Allure
- Poetry

## Setup

Prerequisites: Python 3.10+ and Poetry.

```bash
poetry install
poetry run playwright install chromium
```

## Test Account

The task's sign-up step is a one-time test-data precondition, not part of the scenario under test. Create one dedicated AppFollow account, complete onboarding, and set its credentials in a local `.env` file, which is excluded from Git:

```text
APPFOLLOW_EMAIL=qa-test-account@example.com
APPFOLLOW_PASSWORD=replace-with-test-account-password
```

## Test Data

The workspace needs one available app slot after removing Telegram, if present. The test removes Telegram before it starts to make repeat runs possible, then leaves Telegram tracked for inspection after a successful run.

## Run

```bash
poetry run pytest
```

Allure results are created automatically in `allure-results/` for every CLI or PyCharm pytest run.

## Test Output

- Committed terminal log of the submitted run: `evidence/test-run.log`.
- Allure result with critical severity and business-readable steps.
- Screenshot attached to the Allure result after a successful assertion.
- Trace, screenshot, and video retained in `test-results/` if the test fails.

Generated `allure-results/` and `allure-report/` directories are local artifacts, not source files. In a CI pipeline they should be uploaded as build artifacts or published separately rather than committed to Git.

`allure-pytest` is installed by Poetry and writes `allure-results/`, but the `allure` command is a separate Java CLI.

### Install Allure CLI

Install a Java runtime and the [Allure Commandline](https://github.com/allure-framework/allure2/releases) before rendering the HTML report. On macOS with Homebrew:

```bash
brew install openjdk allure
```

Alternatively, install a JDK from [Eclipse Temurin](https://adoptium.net/temurin/releases/) and download the Allure archive from the release page above. Make the Allure `bin/` directory available on `PATH`, then verify the installation:

```bash
java --version
allure --version
```

Generate and open the HTML report:

```bash
allure generate allure-results --clean --output allure-report
allure open allure-report
```

## Observe And Debug

```bash
poetry run pytest --headed --slowmo 500
PWDEBUG=1 poetry run pytest -s
poetry run pytest --tracing on --video on --screenshot on
```

Open a retained failure trace with:

```bash
poetry run playwright show-trace test-results/<test-artifact>/trace.zip
```

## What Is Covered

- UI login with a dedicated test account.
- Navigation from the Home hub to My apps.
- Google Play app search by a stable direct store URL.
- Exact search-result verification by Google Play app ID.
- Adding Telegram to the workspace and verifying the success notification.
- Reloading My apps and verifying that Telegram is persisted in the workspace.

## What I Would Add With More Time

- A dedicated test workspace with a documented API or stable cleanup contract.
- Negative cases for invalid URLs, duplicate tracking, and search filtering.
- CI workflow with credentials stored in GitHub Actions secrets and Allure report artifacts.
