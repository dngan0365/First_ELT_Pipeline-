import os
from datetime import datetime

from cosmos import DbtDag, ProjectConfig, ProfileConfig, ExecutionConfig, RenderConfig
from cosmos.profiles import SnowflakeUserPasswordProfileMapping


def create_dag():
    profile_config = ProfileConfig(
        profile_name="default",
        target_name="dev",
        profile_mapping=SnowflakeUserPasswordProfileMapping(
            conn_id="snowflake_conn",
            profile_args={
                "database": "dbt_db",
                "schema": "dbt_schema",
                "warehouse": "dbt_wh",
                "role": "ACCOUNTADMIN",
            },
        ),
    )

    return DbtDag(
        dag_id="dbt_dag",
        project_config=ProjectConfig(
            dbt_project_path="/usr/local/airflow/dags/dbt/data_pipeline",
        ),
        profile_config=profile_config,
        execution_config=ExecutionConfig(
            dbt_executable_path=os.path.join(
                os.environ.get("AIRFLOW_HOME", "/usr/local/airflow"),
                "dbt_venv/bin/dbt"
            ),
        ),
        render_config=RenderConfig(
            dbt_deps=False
        ),
        operator_args={
            "install_deps": False
        },
        schedule="@daily",
        start_date=datetime(2023, 9, 10),
        catchup=False,
    )


dbt_snowflake_dag = create_dag()