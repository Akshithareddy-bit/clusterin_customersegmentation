# src/data_preprocessing.py

import pandas as pd

def preprocess_data():

    df = pd.read_csv("data/mall_customers.csv")

    print("\nMissing Values:")
    print(df.isnull().sum())

    df.dropna(inplace=True)

    df.to_csv(
        "data/processed_customers.csv",
        index=False
    )

    print("Data cleaned successfully")

    return df