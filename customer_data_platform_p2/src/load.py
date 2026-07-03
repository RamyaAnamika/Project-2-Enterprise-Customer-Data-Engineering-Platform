import mysql.connector
import pandas as pd
from config.db_config import db_config

def load_to_mysql(df):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INT,
            name VARCHAR(100),
            age INT,
            gender VARCHAR(20),
            email VARCHAR(100),
            phone VARCHAR(20),
            city VARCHAR(100),
            order_id INT,
            order_amount FLOAT,
            order_date DATE,
            rating INT,
            feedback TEXT
        )
    """)

    for _, row in df.iterrows():
        query = """
        INSERT INTO customers VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """

        values = tuple(
            None if pd.isna(value) else value
            for value in row
        )

        cursor.execute(query, values)

    conn.commit()
    conn.close()

    print("Loaded into MySQL successfully")