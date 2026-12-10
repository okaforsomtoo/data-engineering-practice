from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd
from airflow.sdk import DAG, task

DATA_DIR = Path.home() / "Documents" / "data_engineering_practice"
OUTPUT_DIR = Path.home() / "Documents" / "airflow_practice"/ "output"

with DAG(
    dag_id="people_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(seconds=10)},
) as dag:
    
    @task
    def extract():
        df = pd.read_csv(DATA_DIR / "people.csv")
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        raw_path = OUTPUT_DIR / "raw.csv"
        df.to_csv(raw_path, index=False)
        print(f"Extracted {len(df)} rows")
        return str(raw_path)

    @task
    def transform(raw_path):
        df = pd.read_csv(raw_path)
        df["age"] = df["age"].fillna(df["age"].mean())
        df["salary"] = df["salary"].fillna(df["salary"].mean())
        df["high_earner"] = df["salary"] > 50000
        clean_path = OUTPUT_DIR / "clean.csv"
        df.to_csv(clean_path, index=False)
        print(f"Cleaned {len(df)} rows")
        return str(clean_path)

    @task
    def load(clean_path):
        df = pd.read_csv(clean_path)
        high_earners = df[df["high_earner"]]
        out = OUTPUT_DIR / "high_earners.csv"
        high_earners.to_csv(out, index=False)
        print(f"wrote {len(high_earners)} high earners to {out}")

    load(transform(extract()))
