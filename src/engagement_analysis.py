
import pandas as pd


def calculate_user_engagement(data):
    """
    Calculate customer-level engagement metrics.

    Required columns:
    MSISDN/Number, Bearer Id, Dur. (ms),
    Total DL (Bytes), Total UL (Bytes)
    """

    required_columns = [
        "MSISDN/Number",
        "Bearer Id",
        "Dur. (ms)",
        "Total DL (Bytes)",
        "Total UL (Bytes)"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            "Missing required columns: " + str(missing_columns)
        )

    valid_data = data.dropna(
        subset=["MSISDN/Number"]
    ).copy()

    engagement = valid_data.groupby(
        "MSISDN/Number"
    ).agg(
        Session_Frequency=("Bearer Id", "size"),
        Total_Duration=("Dur. (ms)", "sum"),
        Total_Download=("Total DL (Bytes)", "sum"),
        Total_Upload=("Total UL (Bytes)", "sum")
    ).reset_index()

    engagement["Total_Traffic"] = (
        engagement["Total_Download"]
        + engagement["Total_Upload"]
    )

    engagement["Total_Duration_Hours"] = (
        engagement["Total_Duration"] / 3600000
    )

    engagement["Total_Traffic_GB"] = (
        engagement["Total_Traffic"] / (1024 ** 3)
    )

    return engagement
