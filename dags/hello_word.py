from datetime import datetime, timedelta, timezone

from airflow import DAG
from airflow.operators.python import PythonOperator


def hello_world() -> None:
    print("Hello from Airflow!")


default_args = {
    "owner": "data-eng",
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="hello_world",
    description="Starter DAG used to validate local Airflow setup.",
    default_args=default_args,
    start_date=datetime(2024, 1, 1, tzinfo=timezone.utc),
    schedule="@daily",
    catchup=False,
    max_active_runs=1,
    tags=["starter"],
) as dag:
    PythonOperator(
        task_id="hello_task",
        python_callable=hello_world,
        execution_timeout=timedelta(minutes=10),
    )
