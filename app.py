import pandas as pd

data = pd.read_csv("sample_data.csv")

print("Missing values per column:")
print(data.isna().sum())

duplicate_count = data.duplicated().sum()
print(f"\nDuplicate rows: {duplicate_count}")
print("\nRows with missing values:")
for column in data.columns:
    missing_rows = data.index[data[column].isna()].tolist()
    if missing_rows:
        csv_rows = [row + 2 for row in missing_rows]
        print(f"{column}: CSV rows {csv_rows}")

duplicate_rows = data.index[data.duplicated()].tolist()
csv_duplicate_rows = [row + 2 for row in duplicate_rows]
print(f"\nDuplicate rows: CSV rows {csv_duplicate_rows}")
print("\nRule violations:")

for index, row in data.iterrows():
    csv_row = index + 2

    email = row["email"]
    if pd.notna(email) and (
        "@" not in email or "." not in email.split("@")[-1]
    ):
        print(f"Invalid email on CSV row {csv_row}: {email}")

    age = row["age"]
    if pd.notna(age) and not 0 <= age <= 120:
        print(f"Age out of range on CSV row {csv_row}: {age}")
        invalid_email = data["email"].notna() & ~data["email"].apply(
    lambda email: "@" in email and "." in email.split("@")[-1]
)
invalid_age = data["age"].notna() & ~data["age"].between(0, 120)

rows_with_issues = (
    data.isna().any(axis=1)
    | data.duplicated()
    | invalid_email
    | invalid_age
)

quality_score = (~rows_with_issues).mean() * 100

print(f"\nQuality score: {quality_score:.1f}%")
print(f"Rows with issues: {rows_with_issues.sum()} of {len(data)}")