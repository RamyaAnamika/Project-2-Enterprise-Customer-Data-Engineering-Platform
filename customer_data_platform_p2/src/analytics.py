import pandas as pd

def customer_analysis(df):
    print("\nTotal Customers:", df["customer_id"].nunique())

    print("\nAverage Order Amount:")
    print(df["order_amount"].mean())

    print("\nPurchase Frequency:")
    print(df.groupby("customer_id")["order_id"].count())

    print("\nCustomer Lifetime Value:")
    clv = df.groupby("customer_id")["order_amount"].sum()
    print(clv)