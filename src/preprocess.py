import pandas as pd
import os


def preprocess_data():

    # Load raw data
    df = pd.read_csv("data/raw/retail_sales_2020_2025.csv")

    # Convert Date column
    df["Date"] = pd.to_datetime(df["Date"])

    # Create time-based features
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["Quarter"] = df["Date"].dt.quarter

    # Sort data properly
    df = df.sort_values(by="Date")

    # Check for missing values
    if df.isnull().sum().sum() > 0:
        df = df.dropna()

    # Save cleaned data
    os.makedirs("data/processed", exist_ok=True)
    df.to_csv("data/processed/cleaned_sales.csv", index=False)

    print("✅ Data preprocessing completed.")


if __name__ == "__main__":
    preprocess_data()