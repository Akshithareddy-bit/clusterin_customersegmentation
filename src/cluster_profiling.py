# src/cluster_profiling.py

def cluster_profile(df):

    profile = df.groupby("Cluster").mean(
        numeric_only=True
    )

    print("\nCluster Profile")

    print(profile)

    return profile