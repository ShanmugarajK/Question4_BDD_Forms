# GenAI Prompt – Question 4: BDD Forms Automation

## Role
Act as a senior Python test automation architect specializing in Selenium, Behave BDD, Gherkin, and Page Object Model design.

## Application
Forms page: https://qapracticehub.com/#forms

## Objective
Design a maintainable BDD automation framework for the Login and Registration Forms section.

## Mandatory technology
- Python
- Selenium WebDriver
- Behave (BDD)
- Page Object Model
- Explicit waits
- HTML test reporting

## Required project structure
```text
bdd_forms_assignment/
├── features/
│   ├── form_submission.feature
│   ├── steps/
│   │   └── form_steps.py
│   └── environment.py
├── pages/
│   └── forms_page.py
├── utils/
│   └── config.py
├── reports/
├── requirements.txt
└── README.md
```

## Scenario coverage
Create readable Gherkin scenarios for:
1. Login and registration sections are displayed.
2. Valid and invalid login credentials.
3. Required login fields.
4. Password show/hide behavior.
5. Registration required fields.
6. Invalid email and country validation.
7. Successful registration and form reset.

Use Scenario Outlines and data tables when they improve reuse.

## Framework requirements
1. Keep all Selenium locators and browser interactions inside page objects.
2. Keep step definitions thin and reusable; they should express business behavior, not low-level WebDriver operations.
3. Use explicit waits for dynamic elements; avoid arbitrary sleeps.
4. Keep URL, browser options, timeouts, and report paths in configuration.
5. Start and stop WebDriver through Behave hooks.
6. Capture a uniquely named screenshot when a step fails.
7. Generate an HTML report under `reports/`.
8. Add logging, clear assertions, helpful error messages, and a README with exact setup/run commands.
9. Keep test data safe and use only practice-site sample data.
10. Inspect the current live DOM and verify selectors before claiming the suite passes.
11. Do not fabricate execution results. Report browser/site limitations and any assumptions.

## Deliverables
Provide every source file in the required structure, the complete Gherkin feature, reusable steps, page object, hooks, config, requirements, README, and this `Prompt.md`.
