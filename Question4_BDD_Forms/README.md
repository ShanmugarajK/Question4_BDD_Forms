# Question 4 – BDD Forms Automation

BDD automation for the Login and Registration Forms at `https://qapracticehub.com/#forms`.

## Framework
Python, Selenium WebDriver, Behave, Gherkin, Page Object Model, explicit waits, logging, failure screenshots, and HTML reporting.

## Structure
- `features/form_submission.feature`: readable business scenarios
- `features/steps/form_steps.py`: reusable Behave steps
- `features/environment.py`: browser lifecycle, logging, failure screenshots
- `pages/forms_page.py`: locators and UI interactions
- `utils/config.py`: environment-based configuration
- `reports/`: HTML report and failure screenshots

## Setup (PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```
Install Google Chrome. Selenium Manager normally resolves the matching ChromeDriver.

## Run the BDD suite
```powershell
python -m behave
```

## Generate HTML report
```powershell
python -m behave -f html -o reports/behave-report.html
```

## Configuration
```powershell
$env:HEADLESS="false"
$env:FORMS_BASE_URL="https://qapracticehub.com/#forms"
python -m behave
```

Failed steps attempt to save uniquely named PNG files in `reports/screenshots/`. Logs are written to `behave.log`. Verify the current live page selectors and expected messages before final submission; the target site can change independently of this project.
