import pandas as pd
import plotly.express as px
import streamlit as st

from validator import validate_dataset

st.title("Data Quality Validator")
st.write("Upload a CSV, Excel, or JSON dataset to check its quality.")

age_min, age_max = st.sidebar.slider(
    "Allowed age range",
    min_value=0,
    max_value=120,
    value=(0, 120),
)

uploaded_file = st.file_uploader(
    "Choose a dataset",
    type=["csv", "xlsx", "json"],
)

if uploaded_file is not None:
    file_name = uploaded_file.name.lower()

    if file_name.endswith(".csv"):
        data = pd.read_csv(uploaded_file)
    elif file_name.endswith(".xlsx"):
        data = pd.read_excel(uploaded_file)
    else:
        data = pd.read_json(uploaded_file)

    st.success("Dataset loaded successfully.")
    st.write(f"Rows: {len(data)}")
    st.dataframe(data)

    report, summary = validate_dataset(data, age_min, age_max)

    st.subheader("Quick checks")
    col1, col2 = st.columns(2)
    col1.metric("Missing cells", summary["missing_cells"])
    col2.metric("Duplicate rows", summary["duplicate_rows"])

    missing_chart = px.bar(
        x=summary["missing_by_column"].index,
        y=summary["missing_by_column"].values,
        labels={"x": "Column", "y": "Missing values"},
        title="Missing values by column",
    )
    st.plotly_chart(missing_chart, use_container_width=True)

    if "email" not in data.columns:
        st.info("Email check skipped: this dataset has no 'email' column.")

    if "age" not in data.columns:
        st.info("Age check skipped: this dataset has no 'age' column.")

    st.subheader("Validation")
    st.metric("Quality score", f"{summary['quality_score']:.1f}%")

    csv_report = report.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download validation report",
        data=csv_report,
        file_name="validation_report.csv",
        mime="text/csv",
    )

    rows_with_issues = report["has_issues"]
    issue_rows = report.loc[rows_with_issues].copy()

    if not issue_rows.empty:
        issue_rows.insert(0, "Dataset row", issue_rows.index + 1)
        st.subheader("Rows with issues")
        st.dataframe(issue_rows)
    else:
        st.success("No issues found in this dataset.")