# src/clustering.py

from sklearn.cluster import KMeans

def perform_clustering(df, X_scaled):

    model = KMeans(
        n_clusters=5,
        random_state=42
    )

    clusters = model.fit_predict(X_scaled)

    df["Cluster"] = clusters

    return df