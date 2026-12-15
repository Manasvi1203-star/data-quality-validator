import pandas as pd


def validate_dataset(data, age_min=0, age_max=120):
    """Check a dataset and return a report plus summary values."""

    missing_by_column = data.isna().sum()
    missing_cells = int(missing_by_column.sum())
    duplicate_mask = data.duplicated()

    if "email" in data.columns:
        email_values = data["email"].fillna("").astype(str)
        valid_email = email_values.apply(
            lambda email: "@" in email and "." in email.split("@")[-1]
        )
        invalid_email = data["email"].notna() & ~valid_email
    else:
        invalid_email = pd.Series(False, index=data.index)

    if "age" in data.columns:
        age_values = pd.to_numeric(data["age"], errors="coerce")
        invalid_age = data["age"].notna() & (
            age_values.isna()
            | ~age_values.between(age_min, age_max)
        )
    else:
        invalid_age = pd.Series(False, index=data.index)

    rows_with_issues = (
        data.isna().any(axis=1)
        | duplicate_mask
        | invalid_email
        | invalid_age
    )

    report = data.copy()
    report["missing_values"] = data.isna().any(axis=1)
    report["duplicate"] = duplicate_mask
    report["invalid_email"] = invalid_email
    report["invalid_age"] = invalid_age
    report["has_issues"] = rows_with_issues

    if data.empty:
        quality_score = 100.0
    else:
        quality_score = float((~rows_with_issues).mean() * 100)

    summary = {
        "missing_by_column": missing_by_column,
        "missing_cells": missing_cells,
        "duplicate_rows": int(duplicate_mask.sum()),
        "invalid_email_count": int(invalid_email.sum()),
        "invalid_age_count": int(invalid_age.sum()),
        "rows_with_issues": rows_with_issues,
        "quality_score": quality_score,
    }

    return report, summary