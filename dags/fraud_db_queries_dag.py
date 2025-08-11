from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import psycopg2
from configs.db_config import DB_CONFIG, QUERIES

def run_query(query_name):
    query = QUERIES[query_name]
    print(f"Running query: {query_name} -> {query}")

    try:
        # Connect to DB
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        cur.execute(query)
        results = cur.fetchall()
        print(f"✅ Query '{query_name}' returned {len(results)} rows")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"❌ Query '{query_name}' failed: {str(e)}")

# Define DAG
with DAG(
    dag_id="fraud_db_queries_dag",
    start_date=datetime(2025, 8, 1),
    schedule_interval=None,
    catchup=False,
    tags=["fraud", "db"],
) as dag:

    task_transactions = PythonOperator(
        task_id="fetch_transactions",
        python_callable=run_query,
        op_args=["get_transactions"],
    )

    task_users = PythonOperator(
        task_id="fetch_users",
        python_callable=run_query,
        op_args=["get_users"],
    )

    task_flags = PythonOperator(
        task_id="fetch_fraud_flags",
        python_callable=run_query,
        op_args=["get_flags"],
    )

    # Define order: transactions → users → flags
    task_transactions >> task_users >> task_flags
