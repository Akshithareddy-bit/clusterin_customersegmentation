# src/eda.py

import pandas as pd

def perform_eda(df):

    print("\nDataset Shape")
    print(df.shape)

    print("\nStatistics")
    print(df.describe())

    print("\nData Types")
    print(df.dtypes)