
import pandas as pd


def check_data_quality(data):
    """
    Generate a basic data quality report.
    """

    report = pd.DataFrame({
        "Missing_Values": data.isnull().sum(),
        "Missing_Percentage": (
            data.isnull().sum() / len(data)
        ) * 100,
        "Data_Type": data.dtypes.astype(str)
    })

    print("Dataset Shape:", data.shape)
    print("Duplicate Rows:", data.duplicated().sum())

    return report


def clean_telecom_data(data):
    """
    Apply conservative basic cleaning.

    - Creates a copy of the input.
    - Removes exact duplicate rows.
    - Preserves missing values for further analysis.
    - Does not remove statistical outliers.
    """

    cleaned_data = data.copy()

    original_rows = len(cleaned_data)

    cleaned_data = cleaned_data.drop_duplicates()

    removed_rows = original_rows - len(cleaned_data)

    print("Original Rows:", original_rows)
    print("Duplicate Rows Removed:", removed_rows)
    print("Final Rows:", len(cleaned_data))

    return cleaned_data
