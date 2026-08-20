from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator

import sys

sys.path.append("/opt/airflow/publisher")

from publisher import main


default_args = {
    "owner": "mlops",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
}


with DAG(
    dag_id="hourly_data_publisher",

    default_args=default_args,

    description="Publishes 10,000 rows every hour",

    start_date=datetime(2026, 1, 1),

    schedule="@hourly",

    catchup=False,

    tags=["publisher", "mlops"],
) as dag:

    publish_data = PythonOperator(
        task_id="publish_next_batch",

        python_callable=main,
    )

    publish_data