# Authenticated Dashboard Data Extractor

## Overview
A reusable Playwright-based extractor for authenticated dashboards, including login persistence, session validation, protected navigation, and structured data export.

## Business Problem Solved
Internal portals and seller/admin dashboards often hide data behind login flows. This project demonstrates reliable extraction of private records and report artifacts.

## Features
- Credentials loaded from environment variables
- Storage-state session persistence (`storage/auth_state.json`)
- Automatic re-login on expired session
- Multi-page private navigation foundation
- Structured extraction from protected tables
- CSV/JSON exports
- Screenshot capture on extraction failures
- Download-aware browser context

## Security Note
- Secrets are never hardcoded.
- `.env.example` is provided; `.env` and state files are ignored.
- No cookies/tokens are committed.

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
copy .env.example .env
```

## Usage
```bash
python -m src.main
python -m src.main --headed
python -m src.main --output data/output/orders_export
```

## Example Folder
An Expand Testing login demo script and example outputs are included in `example/`.

Run the standalone example:
```bash
python example/expandtesting_example.py --headed
```

Example artifacts are generated in:
- `example/output/expandtesting_output.csv`
- `example/output/expandtesting_output.json`

## Folder Structure
```text
authenticated-dashboard-data-extractor/
+-- README.md
+-- requirements.txt
+-- .env.example
+-- storage/
¦   +-- auth_state.json
+-- downloads/
+-- data/
¦   +-- output/
+-- src/
¦   +-- main.py
¦   +-- auth.py
¦   +-- session.py
¦   +-- dashboard.py
¦   +-- extraction.py
¦   +-- exports.py
¦   +-- models.py
+-- tests/
+-- screenshots/
+-- example/
    +-- expandtesting_example.py
    +-- output/
        +-- expandtesting_output.csv
        +-- expandtesting_output.json
```

## Failure Handling
- Invalid session: attempts re-authentication and refreshes storage state.
- Missing table rows: emits fallback record for pipeline continuity.
- Runtime exception: captures screenshot and returns non-zero exit.

## Limitations / Assumptions
- Demo selectors and URLs must be customized to client dashboard markup.
- 2FA/CAPTCHA is outside scope of this specific repo.

## Freelance Use Cases
- Seller dashboard order exports
- Member portal invoice retrieval
- Admin panel record extraction for accounting operations

## What I Would Customize For a Client
- Login flow details (MFA prompts, custom fields)
- Target private routes and extraction schema
- Job schedules and delivery sinks (S3/Drive/Email)

## Production Improvements
- Multi-account rotation
- Delta compare with previous runs
- Change alerts/webhooks
- Run metadata audit table
