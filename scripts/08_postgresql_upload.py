"""
08_postgresql_upload.py
Load Cleaned Dataset into PostgreSQL
-----------------------------------------
Connects to a PostgreSQL database using credentials stored in a .env
file and uploads the cleaned insurance dataset as a table for downstream
BI tools (e.g., Power BI) to consume.

Required environment variables (.env):
    DB_USERNAME, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME

Input : ../data/cleaned_data/insurance_cleaned.csv
Output: PostgreSQL table 'insurance_claims_cleaned'
"""

import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
import psycopg2

BASE_DIR = os.path.join("..", "data")
CLEANED_PATH = os.path.join(BASE_DIR, "cleaned_data", "insurance_cleaned.csv")


def get_db_credentials():
    load_dotenv()
    return {
        "username": os.getenv("DB_USERNAME"),
        "password": os.getenv("DB_PASSWORD"),
        "host": os.getenv("DB_HOST"),
        "port": os.getenv("DB_PORT"),
        "database": os.getenv("DB_NAME"),
    }


def create_db_engine(creds: dict):
    engine = create_engine(
        f"postgresql+psycopg2://{creds['username']}:{creds['password']}"
        f"@{creds['host']}:{creds['port']}/{creds['database']}"
    )
    return engine


def test_connection(creds: dict) -> bool:
    try:
        conn = psycopg2.connect(
            dbname=creds["database"], user=creds["username"],
            password=creds["password"], host=creds["host"], port=creds["port"]
        )
        print("Connection successful!")
        conn.close()
        return True
    except Exception as e:
        print("Connection failed:", e)
        return False


def upload_to_postgres(df: pd.DataFrame, engine, table_name: str = "insurance_claims_cleaned") -> None:
    df.to_sql(table_name, engine, if_exists="replace", index=False)
    print(f"Dataset successfully loaded into PostgreSQL table '{table_name}'")


def main():
    creds = get_db_credentials()
    if not test_connection(creds):
        return
    engine = create_db_engine(creds)
    df = pd.read_csv(CLEANED_PATH)
    upload_to_postgres(df, engine)


if __name__ == "__main__":
    main()
