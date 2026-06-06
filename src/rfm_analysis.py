# src/rfm_analysis.py

def create_rfm(df):

    df["Recency"] = 30 - (df.index % 30)

    df["Frequency"] = (df["SpendingScore"] // 10) + 1

    df["Monetary"] = df["AnnualIncomeINR"]

    return df