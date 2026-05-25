# CAPTCHA Bypassing — NU FLEX Login Automation

A Selenium-based Python script that automates login to the NU FLEX student portal by interacting with the reCAPTCHA checkbox.

## How It Works

1. Opens the FLEX login page in a Chrome browser
2. Locates and switches into the reCAPTCHA iframe
3. Clicks the reCAPTCHA checkbox
4. Waits for validation, then fills in credentials and submits

## Requirements

- Python 3.x
- Google Chrome

```bash
pip install selenium webdriver-manager
```

## Usage

Update the `username` and `password` fields in `flex.py`, then run:

```bash
python flex.py
```

> Note: This script relies on a timing-based approach for reCAPTCHA interaction and may not work if Google's challenge threshold changes.
