def validate_customers(df):
    required_columns = ["customer_id", "name", "email"]

    for col in required_columns:
        if col not in df.columns:
            raise ValueError(f"{col} missing")

    print("Validation completed")
    return df