
import os
import pandas as pd


def load_telecom_data(file_path):
    """
    Load telecom data from a CSV or Excel file.

    Parameters:
        file_path (str): Location of the dataset.

    Returns:
        pandas.DataFrame: Loaded telecom dataset.
    """

    if not os.path.isfile(file_path):
        raise FileNotFoundError(
            "Dataset file not found: " + file_path
        )

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".csv":
        data = pd.read_csv(file_path)

    elif extension in [".xlsx", ".xls"]:
        data = pd.read_excel(file_path)

    else:
        raise ValueError(
            "Unsupported file format. Use CSV or Excel."
        )

    if data.empty:
        raise ValueError("The dataset is empty.")

    return data


def display_data_information(data):
    """
    Display basic information about the dataset.
    """

    print("Dataset Shape:", data.shape)

    print("\\nColumn Names:")
    print(data.columns.tolist())

    print("\\nMissing Values:")
    print(data.isnull().sum())

    print("\\nFirst Five Rows:")
    print(data.head())
