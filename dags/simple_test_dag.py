from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def hello_world():
    print("Hello Airflow on Windows! ✅")

with DAG(
    'simple_test_dag',
    start_date=datetime(2025, 8, 10),
    schedule_interval=None,  # manual trigger
    catchup=False,
    tags=['windows', 'test']
) as dag:

    task_hello = PythonOperator(
        task_id='hello_task',
        python_callable=hello_world
    )
