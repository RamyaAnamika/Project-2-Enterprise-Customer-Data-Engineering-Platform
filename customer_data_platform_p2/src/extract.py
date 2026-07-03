import pandas as pd
import json

def load_csv(path):
    return pd.read_csv(path)

def load_excel(path):
    return pd.read_excel(path)

def load_json(path):
    with open(path, "r") as file:
        data = json.load(file)
    return pd.DataFrame(data)