import pandas as pd

def clean_customers(df):
    # Remove duplicates
    df = df.drop_duplicates()

    # Fill missing values
    df["phone"] = df["phone"].fillna("Unknown")
    df["email"] = df["email"].fillna("Not Available")

    # Standardize names
    df["name"] = df["name"].str.title()

    return df


def merge_data(customers, orders, feedback):
    merged = pd.merge(customers, orders, on="customer_id", how="left")
    merged = pd.merge(merged, feedback, on="customer_id", how="left")
    return merged