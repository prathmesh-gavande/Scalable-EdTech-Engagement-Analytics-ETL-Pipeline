from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    "owner": "Prathmesh",
    "depends_on_past": False,
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="edtech_etl_pipeline",
    description="Daily EdTech Spark ETL Pipeline (Bronze → Silver → Gold)",
    default_args=default_args,
    start_date=datetime(2026, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["spark", "hdfs", "hive", "airflow"],
) as dag:

    bronze_to_silver = BashOperator(
        task_id="bronze_to_silver",
        bash_command="""
        source /home/sunbeam/airflow-venv/bin/activate && \
        spark-submit \
        --master spark://localhost:7077 \
        /home/sunbeam/Desktop/EdTech_ETL_pipeline/spark/bronze_to_silver.py
        """
    )

    silver_enrichment = BashOperator(
        task_id="silver_enrichment",
        bash_command="""
        source /home/sunbeam/airflow-venv/bin/activate && \
        spark-submit \
        --master spark://localhost:7077 \
        /home/sunbeam/Desktop/EdTech_ETL_pipeline/spark/silver_enrichment_vle.py
        """
    )

    silver_to_gold = BashOperator(
        task_id="silver_to_gold",
        bash_command="""
        source /home/sunbeam/airflow-venv/bin/activate && \
        spark-submit \
        --master spark://localhost:7077 \
        /home/sunbeam/Desktop/EdTech_ETL_pipeline/spark/silver_to_gold_daily.py
        """
    )

    bronze_to_silver >> silver_enrichment >> silver_to_gold
