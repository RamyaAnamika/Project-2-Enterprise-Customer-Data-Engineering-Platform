import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from extract import load_csv, load_excel, load_json
from validate import validate_customers
from transform import clean_customers, merge_data
from load import load_to_mysql
from analytics import customer_analysis

customers = load_csv("data/raw/customers.csv")
orders = load_excel("data/raw/orders.xlsx")
feedback = load_json("data/raw/customer_feedback.json")

customers = validate_customers(customers)
customers = clean_customers(customers)

final_df = merge_data(customers, orders, feedback)

print(final_df)

final_df.to_csv("data/processed/final_customers.csv", index=False)

load_to_mysql(final_df)

customer_analysis(final_df)