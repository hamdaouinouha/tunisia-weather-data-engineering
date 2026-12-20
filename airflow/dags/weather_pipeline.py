import os
import subprocess
import sys
from pathlib import Path

import pendulum
from airflow.sdk import dag, task


# Chemins du projet dans le conteneur Airflow
PROJECT_DIR = Path("/usr/local/airflow/project")
INGESTION_SCRIPT = PROJECT_DIR / "ingestion" / "fetch_weather.py"
DBT_PROJECT_DIR = PROJECT_DIR / "dbt" / "weather_dbt"
DBT_EXECUTABLE = "/usr/local/airflow/dbt_venv/bin/dbt"


@dag(
    dag_id="weather_pipeline",
    description="Pipeline Data Engineering pour les données météo tunisiennes",
    start_date=pendulum.datetime(2026, 12, 16, tz="Africa/Tunis"),
    schedule="@daily",
    catchup=False,
    max_active_runs=1,
    default_args={
        "owner": "data-engineering",
        "retries": 2,
        "retry_delay": pendulum.duration(minutes=5),
    },
    tags=["weather", "data-engineering", "dbt"],
)
def weather_pipeline():

    @task
    def fetch_weather():
        """Extract weather data and load it into PostgreSQL."""

        env = os.environ.copy()

        # PostgreSQL est accessible depuis Docker via ce hostname.
        env["DB_HOST"] = "host.docker.internal"

        subprocess.run(
            [sys.executable, str(INGESTION_SCRIPT)],
            cwd=str(PROJECT_DIR),
            env=env,
            check=True,
        )

    @task
    def dbt_run():
        """Build staging and mart models."""

        subprocess.run(
            [
                DBT_EXECUTABLE,
                "run",
                "--project-dir", str(DBT_PROJECT_DIR),
                "--profiles-dir", str(DBT_PROJECT_DIR),
            ],
            check=True,
        )

    @task
    def dbt_test():
        """Run dbt data quality tests."""

        subprocess.run(
            [
                DBT_EXECUTABLE,
                "test",
                "--project-dir", str(DBT_PROJECT_DIR),
                "--profiles-dir", str(DBT_PROJECT_DIR),
            ],
            check=True,
        )

    # Définition de l'ordre d'exécution
    ingestion = fetch_weather()
    transformation = dbt_run()
    validation = dbt_test()

    ingestion >> transformation >> validation


weather_pipeline()
