import pandas as pd

from validator import validate_dataset


def test_finds_missing_values_and_duplicates():
    data = pd.DataFrame(
        [
            {"name": "Asha", "email": "asha@example.com", "age": 16},
            {"name": "Asha", "email": "asha@example.com", "age": 16},
            {"name": "Mira", "email": "mira@example.com", "age": None},
        ]
    )

    report, summary = validate_dataset(data)

    assert summary["missing_cells"] == 1
    assert summary["duplicate_rows"] == 1
    assert int(report["has_issues"].sum()) == 2


def test_finds_invalid_email_and_age():
    data = pd.DataFrame(
        [
            {"name": "Ben", "email": "ben.example.com", "age": 170},
            {"name": "Mira", "email": "mira@example.com", "age": "sixteen"},
        ]
    )

    report, summary = validate_dataset(data)

    assert summary["invalid_email_count"] == 1
    assert summary["invalid_age_count"] == 2


def test_works_when_email_and_age_columns_are_absent():
    data = pd.DataFrame({"city": ["Delhi", "Mumbai"]})

    report, summary = validate_dataset(data)

    assert not report["invalid_email"].any()
    assert not report["invalid_age"].any()
    assert summary["quality_score"] == 100.0


def test_uses_custom_age_range():
    data = pd.DataFrame({"age": [16, 25]})

    report, summary = validate_dataset(data, age_min=18, age_max=65)

    assert report["invalid_age"].tolist() == [True, False]
    assert summary["quality_score"] == 50.0