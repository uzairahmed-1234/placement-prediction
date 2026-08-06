import os
import pandas as pd

# Build the path relative to this file's location so it works on any machine
_PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_DATA_PATH = os.path.join(_PROJECT_ROOT, "data", "placement_data.csv")

def load_data():
    df = pd.read_csv(_DATA_PATH)
    return df

def get_summary(df):
    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "target": "placement status"
    }

if __name__ == "__main__":
    df = load_data()
    summary = get_summary(df)
    print("Summary:", summary)


    print("\nFirst 5 rows:")
    print(df.head())
    print(df.tail())

