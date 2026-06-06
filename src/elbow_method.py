from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import os

def elbow_method(X_scaled):

    os.makedirs("outputs/plots", exist_ok=True)

    wcss = []

    for i in range(1, 11):
        model = KMeans(n_clusters=i, random_state=42)
        model.fit(X_scaled)
        wcss.append(model.inertia_)

    plt.plot(range(1, 11), wcss)
    plt.title("Elbow Method")
    plt.savefig("outputs/plots/elbow_method.png")
    plt.close()