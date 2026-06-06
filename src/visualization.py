import os
import matplotlib.pyplot as plt
import seaborn as sns

def create_plots(df):

    os.makedirs("outputs/plots", exist_ok=True)

    # Age Distribution
    plt.figure(figsize=(8,5))
    sns.histplot(df["Age"], bins=10)
    plt.title("Age Distribution")
    plt.savefig("outputs/plots/age_distribution.png")
    plt.close()

    # Gender Distribution
    plt.figure(figsize=(6,4))
    sns.countplot(x="Gender", data=df)
    plt.title("Gender Distribution")
    plt.savefig("outputs/plots/gender_distribution.png")
    plt.close()

    # Income Distribution
    plt.figure(figsize=(8,5))
    sns.histplot(df["AnnualIncomeINR"], bins=10)
    plt.title("Income Distribution")
    plt.savefig("outputs/plots/income_distribution.png")
    plt.close()

    # Spending Score Distribution
    plt.figure(figsize=(8,5))
    sns.histplot(df["SpendingScore"], bins=10)
    plt.title("Spending Score Distribution")
    plt.savefig("outputs/plots/spending_distribution.png")
    plt.close()

    # Cluster Scatter Plot
    plt.figure(figsize=(8,5))
    sns.scatterplot(
        x="AnnualIncomeINR",
        y="SpendingScore",
        hue="Cluster",
        data=df
    )
    plt.title("Customer Segments")
    plt.savefig("outputs/plots/customer_segments.png")
    plt.close()