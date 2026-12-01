
import matplotlib.pyplot as plt
import pandas as pd


def plot_top_customers(
    data,
    metric,
    title,
    top_n=10
):
    """
    Display a horizontal bar chart of top customers.
    """

    if metric not in data.columns:
        raise ValueError(
            "Metric not found: " + metric
        )

    top_data = data.nlargest(
        top_n,
        metric
    ).copy()

    plt.figure(figsize=(10, 6))

    plt.barh(
        top_data["MSISDN/Number"].astype(str),
        top_data[metric],
        color="#A8DCC5"
    )

    plt.title(title, fontsize=14)
    plt.xlabel(metric)
    plt.ylabel("Customer ID")
    plt.gca().invert_yaxis()

    plt.tight_layout()
    plt.show()


def plot_satisfaction_distribution(data):
    """
    Display customer satisfaction score distribution.
    """

    if "Satisfaction_Score" not in data.columns:
        raise ValueError(
            "Satisfaction_Score column not found."
        )

    plt.figure(figsize=(9, 5))

    plt.hist(
        data["Satisfaction_Score"].dropna(),
        bins=20,
        color="#F6D6AD",
        edgecolor="white"
    )

    plt.title("Customer Satisfaction Score Distribution")
    plt.xlabel("Satisfaction Score")
    plt.ylabel("Number of Customers")

    plt.tight_layout()
    plt.show()


def plot_satisfaction_groups(data):
    """
    Display the number of customers in each satisfaction group.
    """

    if "Satisfaction_Level" not in data.columns:
        raise ValueError(
            "Satisfaction_Level column not found."
        )

    counts = data["Satisfaction_Level"].value_counts()

    plt.figure(figsize=(8, 5))

    plt.bar(
        counts.index,
        counts.values,
        color=["#A8DCC5", "#F6D6AD"]
    )

    plt.title("Customer Satisfaction Groups")
    plt.xlabel("Satisfaction Level")
    plt.ylabel("Number of Customers")

    plt.tight_layout()
    plt.show()
