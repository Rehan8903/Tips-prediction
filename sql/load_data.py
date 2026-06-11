import pandas as pd
import sqlite3
import os

# Get current script directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Build correct path
csv_path = os.path.join(BASE_DIR, "../data/raw/tips.csv")

# Load data
df = pd.read_csv(csv_path)

# Create DB path
db_path = os.path.join(BASE_DIR, "../data/tips.db")

conn = sqlite3.connect(db_path)

df.to_sql("tips", conn, if_exists="replace", index=False)

print("Data loaded successfully into SQL!")