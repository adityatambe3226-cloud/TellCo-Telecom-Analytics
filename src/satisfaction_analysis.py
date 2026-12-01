
import pandas as pd
import numpy as np

from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.cluster import KMeans
from scipy.spatial.distance import cdist


def calculate_customer_satisfaction(engagement, experience):

    # Merge engagement and experience data
    data = pd.merge(
        engagement,
        experience,
        on="MSISDN/Number",
        how="inner"
    )

    engagement_features = [
        "Session_Frequency",
        "Total_Duration",
        "Total_Traffic"
    ]

    experience_features = [
        "Avg_TCP_Retransmission",
        "Avg_RTT",
        "Avg_Throughput"
    ]

    features = engagement_features + experience_features

    # Prepare data
    ml_data = data[features].copy()
    ml_data = ml_data.replace([np.inf, -np.inf], np.nan)
    ml_data = ml_data.fillna(ml_data.median())
    ml_data = np.log1p(ml_data.clip(lower=0))

    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(ml_data)

    # Engagement clustering
    engagement_scaled = scaled_data[:, :3]

    engagement_model = KMeans(
        n_clusters=3,
        random_state=42,
        n_init=10
    )

    engagement_clusters = engagement_model.fit_predict(
        engagement_scaled
    )

    engagement_profile = pd.DataFrame(
        engagement_scaled,
        columns=engagement_features
    )

    engagement_profile["Cluster"] = engagement_clusters

    engagement_means = engagement_profile.groupby(
        "Cluster"
    )[engagement_features].mean()

    engagement_means["Overall_Engagement"] = (
        engagement_means[engagement_features].mean(axis=1)
    )

    lowest_engagement_cluster = (
        engagement_means["Overall_Engagement"].idxmin()
    )

    engagement_centroid = (
        engagement_model.cluster_centers_[
            lowest_engagement_cluster
        ].reshape(1, -1)
    )

    engagement_score = cdist(
        engagement_scaled,
        engagement_centroid,
        metric="euclidean"
    ).flatten()

    # Experience clustering
    experience_scaled = scaled_data[:, 3:]

    experience_model = KMeans(
        n_clusters=3,
        random_state=42,
        n_init=10
    )

    experience_clusters = experience_model.fit_predict(
        experience_scaled
    )

    experience_profile = pd.DataFrame(
        experience_scaled,
        columns=experience_features
    )

    experience_profile["Cluster"] = experience_clusters

    experience_means = experience_profile.groupby(
        "Cluster"
    )[experience_features].mean()

    experience_means["Poor_Experience_Score"] = (
        experience_means["Avg_TCP_Retransmission"]
        + experience_means["Avg_RTT"]
        - experience_means["Avg_Throughput"]
    )

    worst_experience_cluster = (
        experience_means["Poor_Experience_Score"].idxmax()
    )

    experience_centroid = (
        experience_model.cluster_centers_[
            worst_experience_cluster
        ].reshape(1, -1)
    )

    experience_score = cdist(
        experience_scaled,
        experience_centroid,
        metric="euclidean"
    ).flatten()

    # Normalize scores
    score_data = pd.DataFrame({
        "Engagement_Score": engagement_score,
        "Experience_Score": experience_score
    }, index=data.index)

    score_scaler = MinMaxScaler()

    normalized_scores = score_scaler.fit_transform(
        score_data
    )

    data["Engagement_Score"] = normalized_scores[:, 0]
    data["Experience_Score"] = normalized_scores[:, 1]

    data["Satisfaction_Score"] = (
        data["Engagement_Score"]
        + data["Experience_Score"]
    ) / 2

    # Final satisfaction clusters
    final_model = KMeans(
        n_clusters=2,
        random_state=42,
        n_init=10
    )

    data["Satisfaction_Cluster"] = final_model.fit_predict(
        data[["Engagement_Score", "Experience_Score"]]
    )

    cluster_means = data.groupby(
        "Satisfaction_Cluster"
    )["Satisfaction_Score"].mean()

    more_satisfied_cluster = cluster_means.idxmax()

    data["Satisfaction_Level"] = np.where(
        data["Satisfaction_Cluster"] == more_satisfied_cluster,
        "More Satisfied",
        "Less Satisfied"
    )

    return data
