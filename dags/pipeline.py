from datetime import datetime, timedelta

from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator


# Konfigurasi default untuk seluruh task
default_args = {
    "owner": "data-engineering",
    "retries": 2,
    "retry_delay": timedelta(minutes=1),
}


# Definisi DAG
with DAG(
    dag_id="ecommerce_data_pipeline",
    description="End-to-end data processing workflow for Online Retail",
    default_args=default_args,
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["ecommerce", "data-processing"],
) as dag:

    # 1. Data ingestion
    ingestion = BashOperator(
        task_id="data_ingestion",
        bash_command="python /opt/airflow/src/ingestion/ingest_data.py",
    )

    # 2. Data validation
    validation = BashOperator(
        task_id="data_validation",
        bash_command="python /opt/airflow/src/validation/validate_data.py",
    )

    # 3. Data cleaning
    cleaning = BashOperator(
        task_id="data_cleaning",
        bash_command="python /opt/airflow/src/transformation/clean_data.py",
    )

    # 4. Load data into staging
    load_staging = BashOperator(
        task_id="load_staging",
        bash_command="python /opt/airflow/src/modeling/load_staging.py",
    )

    # 5. Create star schema
    create_star_schema = BashOperator(
        task_id="create_star_schema",
        bash_command="python /opt/airflow/src/modeling/create_star_schema.py",
    )

    # 6. Test star schema
    test_star_schema = BashOperator(
        task_id="test_star_schema",
        bash_command="python /opt/airflow/src/modeling/test_star_schema.py",
    )

    # Urutan eksekusi pipeline
    (
        ingestion
        >> validation
        >> cleaning
        >> load_staging
        >> create_star_schema
        >> test_star_schema
    )
