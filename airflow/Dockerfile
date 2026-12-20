FROM astrocrpublic.azurecr.io/runtime:3.4-1

# Create an isolated Python environment for dbt
RUN python -m venv /usr/local/airflow/dbt_venv && \
    /usr/local/airflow/dbt_venv/bin/pip install --no-cache-dir \
    --index-url https://pypi.org/simple \
    --timeout 120 \
    --retries 10 \
    dbt-core==1.13.0b1 \
    dbt-postgres==1.11.0
