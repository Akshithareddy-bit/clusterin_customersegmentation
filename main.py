# main.py
from src.elbow_method import elbow_method
from src.data_preprocessing import preprocess_data
from src.eda import perform_eda
from src.rfm_analysis import create_rfm
from src.pca_analysis import perform_pca
from src.clustering import perform_clustering
from src.cluster_profiling import cluster_profile
from src.visualization import create_plots

print("\nCustomer Segmentation Project")

df = preprocess_data()

perform_eda(df)

df = create_rfm(df)

X_scaled, X_pca = perform_pca(df)
elbow_method(X_scaled)

df = perform_clustering(
    df,
    X_scaled
)
df.to_csv(
    "outputs/cluster_results.csv",
    index=False
)
cluster_profile(df)

create_plots(df)

print("\nProject Completed Successfully")