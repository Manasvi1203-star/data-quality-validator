# Data Quality Validator

A small Streamlit app for checking datasets in CSV, Excel (`.xlsx`), and JSON formats.

## Features

- Upload a dataset and preview its rows.
- Count missing cells and duplicate rows.
- Check email formatting and numeric age values.
- Set an allowed age range in the sidebar.
- View a data quality score and rows with issues.
- Download a CSV validation report.

## How the checks work

- The email check looks for an `@` and a dot after it. This is a basic format check, not a complete check of every valid email address.
- The age check requires a numeric value within the selected range. The default range is 0–120.
- Duplicate checking marks repeated rows after their first occurrence.
- The quality score is the percentage of rows with no detected issues. Multiple issues in one row count as one affected row.

## Setup

In a PowerShell terminal opened in the project folder, create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, allow it for this terminal session and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Run the app

```powershell
python -m streamlit run dashboard.py
```

## Run the tests

```powershell
python -m pytest -q
```
## Preview

![Data Quality Validator dashboard](dashboard-preview.png)