# Enterprise Customer Data Engineering Platform

## Project Overview

The **Enterprise Customer Data Engineering Platform** is an end-to-end ETL (Extract, Transform, Load) pipeline built using Python, Pandas, NumPy, and MySQL.

This project collects customer data from multiple sources such as CSV, Excel, and JSON files, cleans and validates the data, merges it into a unified customer profile, stores it in MySQL, and generates business analytics.

It simulates how real companies manage customer information for analytics, CRM systems, and machine learning applications.

---

## Technologies Used

* Python
* NumPy
* Pandas
* MySQL
* OpenPyXL
* JSON
* CSV

---

## Project Structure

customer_data_platform/

│── data/

│   │── raw/

│   │   │── customers.csv

│   │   │── orders.xlsx

│   │   │── customer_feedback.json

│   │── processed/

│   │── exports/

│

│── logs/

│   │── pipeline.log

│

│── config/

│   │── db_config.py

│

│── src/

│   │── extract.py

│   │── validate.py

│   │── transform.py

│   │── load.py

│   │── analytics.py

│   │── pipeline.py

│

│── requirements.txt

│── README.md

---

## Features

* Import customer data from CSV, Excel, and JSON files
* Validate incoming customer records
* Remove duplicate customer data
* Handle missing and inconsistent values
* Standardize customer names and contact details
* Merge customer, orders, and feedback datasets
* Store cleaned data into MySQL database
* Generate customer analytics
* Calculate customer lifetime value (CLV)
* Analyze purchase frequency
* Export cleaned datasets for machine learning

---

## ETL Workflow

### 1. Extract

Load data from multiple sources:

* customers.csv
* orders.xlsx
* customer_feedback.json

### 2. Transform

Perform data cleaning:

* Remove duplicates
* Handle null values
* Standardize names
* Merge datasets

### 3. Load

Store processed data into MySQL database.

---

## Database Setup

Create database:

```sql
CREATE DATABASE customer_db;
USE customer_db;
```

Update database credentials inside:

config/db_config.py

```python
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",
    "database": "customer_db"
}
```

---

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install pandas numpy mysql-connector-python openpyxl requests
```

---

## How to Run

Go to project folder:

```bash
cd customer_data_platform
```

Run pipeline:

```bash
python src/pipeline.py
```

---

## Sample Output

Validation completed

Loaded into MySQL successfully

Total Customers: 5

Average Order Amount: 1420.0

Purchase Frequency:

Customer 1 → 2 orders

Customer 2 → 1 order

Customer 3 → 1 order

Customer 5 → 1 order

Customer Lifetime Value:

Customer 1 → 2700

Customer 2 → 800

Customer 3 → 600

Customer 5 → 3000

---

## Business Use Cases

* Customer Relationship Management (CRM)
* Customer Segmentation
* Marketing Analytics
* Customer Behavior Analysis
* Machine Learning Data Preparation
* Business Intelligence Reporting

---

## Future Improvements

* API integration
* Automated scheduling
* Logging system
* Customer segmentation using ML
* Dashboard visualization
* Data quality reporting

---

## Author

Ramya B
