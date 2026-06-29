from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from src.extract.download_cnpj import download_files
from src.transform.bronze_to_silver import process_bronze_to_silver
from src.transform.silver_to_gold import create_gold_layer

default_args = {
    'owner': 'teddy-data',
    'depends_on_past': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'cnpj_medallion_pipeline',
    default_args=default_args,
    description='Pipeline Medallion CNPJ - Teddy Open Finance',
    schedule_interval=None,
    start_date=datetime(2025, 1, 1),
    catchup=False,
    tags=['cnpj', 'medallion'],
) as dag:

    download = PythonOperator(
        task_id='download_raw',
        python_callable=download_files,
    )

    bronze_silver = PythonOperator(
        task_id='bronze_to_silver',
        python_callable=process_bronze_to_silver,
    )

    silver_gold = PythonOperator(
        task_id='silver_to_gold',
        python_callable=create_gold_layer,
    )

    download >> bronze_silver >> silver_gold