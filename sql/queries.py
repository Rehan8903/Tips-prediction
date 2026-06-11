import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.abspath(os.path.join(BASE_DIR, "../data/tips.db"))


def run_query(query: str) -> pd.DataFrame:
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(query, conn)


# 🧠 All business queries in one place
queries = {

    "avg_tip_by_day": """
        SELECT
            day,
            ROUND(AVG(tip), 2) AS avg_tip,
            COUNT(*) AS total_orders
        FROM tips
        GROUP BY day
        ORDER BY avg_tip DESC;
    """,

    "avg_tip_by_time": """
        SELECT
            time,
            ROUND(AVG(tip), 2) AS avg_tip,
            ROUND(AVG(total_bill), 2) AS avg_bill
        FROM tips
        GROUP BY time;
    """,

    "avg_tip_by_size": """
        SELECT
            size,
            ROUND(AVG(tip), 2) AS avg_tip,
            COUNT(*) AS frequency
        FROM tips
        GROUP BY size
        ORDER BY size;
    """,

    "avg_tip_by_smoker": """
        SELECT
            smoker,
            ROUND(AVG(tip), 2) AS avg_tip,
            COUNT(*) AS total
        FROM tips
        GROUP BY smoker;
    """,

    "deep_analysis": """
        SELECT
            day,
            time,
            size,
            ROUND(AVG(tip), 2) AS avg_tip
        FROM tips
        GROUP BY day, time, size
        ORDER BY avg_tip DESC;
    """
}


if __name__ == "__main__":

    for name, query in queries.items():
        print(f"\n\n===== {name} =====\n")
        result = run_query(query)
        print(result)