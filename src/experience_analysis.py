
import pandas as pd


def most_common_handset(series):
    modes = series.dropna().mode()

    if len(modes) > 0:
        return modes.iloc[0]

    return None


def calculate_user_experience(data):

    required_columns = [
        "MSISDN/Number",
        "TCP DL Retrans. Vol (Bytes)",
        "TCP UL Retrans. Vol (Bytes)",
        "Avg RTT DL (ms)",
        "Avg RTT UL (ms)",
        "Avg Bearer TP DL (kbps)",
        "Avg Bearer TP UL (kbps)",
        "Handset Type"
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

    experience = valid_data.groupby(
        "MSISDN/Number"
    ).agg(
        Avg_TCP_DL_Retransmission=(
            "TCP DL Retrans. Vol (Bytes)", "mean"
        ),
        Avg_TCP_UL_Retransmission=(
            "TCP UL Retrans. Vol (Bytes)", "mean"
        ),
        Avg_RTT_DL=("Avg RTT DL (ms)", "mean"),
        Avg_RTT_UL=("Avg RTT UL (ms)", "mean"),
        Avg_Throughput_DL=(
            "Avg Bearer TP DL (kbps)", "mean"
        ),
        Avg_Throughput_UL=(
            "Avg Bearer TP UL (kbps)", "mean"
        ),
        Handset_Type=("Handset Type", most_common_handset)
    ).reset_index()

    experience["Avg_TCP_Retransmission"] = (
        experience["Avg_TCP_DL_Retransmission"]
        + experience["Avg_TCP_UL_Retransmission"]
    ) / 2

    experience["Avg_RTT"] = (
        experience["Avg_RTT_DL"]
        + experience["Avg_RTT_UL"]
    ) / 2

    experience["Avg_Throughput"] = (
        experience["Avg_Throughput_DL"]
        + experience["Avg_Throughput_UL"]
    ) / 2

    return experience
