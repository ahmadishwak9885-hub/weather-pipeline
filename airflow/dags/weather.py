import os
from datetime import datetime

import requests
from airflow.providers.databricks.operators.databricks import DatabricksRunNowOperator
from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG, task

with DAG("weather_pipeline", start_date=datetime(2026, 12, 1), schedule="@daily", catchup=False,
         default_args={"retries": 2}) as dag:

    @task
    def sync_fivetran():
        r = requests.post(
            f"https://api.fivetran.com/v1/connections/{os.environ['FIVETRAN_CONNECTION_ID']}/sync",
            auth=(os.environ["FIVETRAN_KEY"], os.environ["FIVETRAN_SECRET"]), timeout=30)
        r.raise_for_status()

    transform = DatabricksRunNowOperator(task_id="databricks_transform",
        databricks_conn_id="databricks_default", job_id=int(os.environ["DATABRICKS_JOB_ID"]))
    dbt = BashOperator(task_id="dbt_build",
        bash_command="cd /opt/project/dbt && dbt build --profiles-dir .")

    sync_fivetran() >> transform >> dbt
