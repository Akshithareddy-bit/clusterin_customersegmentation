# src/pca_analysis.py

from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

def perform_pca(df):

    X = df[
        [
            "Age",
            "AnnualIncomeINR",
            "SpendingScore"
        ]
    ]

    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)

    pca = PCA(n_components=2)

    X_pca = pca.fit_transform(X_scaled)

    return X_scaled, X_pca