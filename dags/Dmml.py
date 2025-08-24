from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

# Default arguments for tasks
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': True,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Define DAG
with DAG(
    dag_id='customer_churn_pipeline',
    default_args=default_args,
    description='End-to-End Customer Churn Data Pipeline',
    schedule_interval='@daily',  # runs once daily
    start_date=datetime(2025, 8, 1),
    catchup=False,
    tags=['customer_churn', 'ml', 'pipeline'],
) as dag:

    # Task 1: Data Ingestion
    ingest = BashOperator(
        task_id='data_ingestion',
        bash_command='python /opt/airflow/Assignment/SrcCode/ingestion_test.py'
    )

    # Task 2: Data Validation
    validate = BashOperator(
        task_id='data_validation',
        bash_command='python /opt/airflow/Assignment/SrcCode/data_validator.py'
    )

    # Task 3: Feature Transformation
    transform = BashOperator(
        task_id='feature_transformation',
        bash_command='python /opt/airflow/Assignment/SrcCode/FeatureStore.py'
    )

    # Task 4: Model Training (from notebook/script)
    train_model = BashOperator(
        task_id='train_model',
        bash_command='papermill /opt/airflow/Assignment/SrcCode/churn_analytics.ipynb /opt/airflow/Assignment/Logs/churn_output.ipynb'
    )

    # Define task dependencies
    ingest >> validate >> transform >> train_model
