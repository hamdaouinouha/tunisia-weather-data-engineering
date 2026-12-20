# Tunisia Weather Data Engineering Platform

An end-to-end Data Engineering project that collects weather data from 24 Tunisian cities using the Open-Meteo API, stores it in PostgreSQL, transforms it with dbt, orchestrates workflows with Apache Airflow, and visualizes the results through Power BI.

## Project Architecture

Open-Meteo API → Python Ingestion → PostgreSQL → dbt → Apache Airflow → Power BI

## Technologies

- **Python** — Data extraction and ingestion
- **Open-Meteo API** — Weather data source
- **PostgreSQL** — Data storage
- **Docker** — Database containerization
- **dbt Core** — Data transformation and quality tests
- **Apache Airflow** — Workflow orchestration
- **Power BI** — Data visualization

## Dashboard

The Power BI dashboard contains three pages:

- **Overview** — General weather indicators
- **Cities** — Comparison between Tunisian cities
- **Trends** — Exploration of available weather observations over time

## Project Structure

```text
tunisia-weather-data-engineering/
├── airflow/
├── dashboard/
├── data/
├── dbt/
├── ingestion/
├── sql/
├── tests/
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

## Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd tunisia-weather-data-engineering
```

### 2. Configure environment variables

Create a `.env` file based on `.env.example` and configure your local database credentials.

Never publish your `.env` file or database credentials.

### 3. Install dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 4. Start PostgreSQL

```powershell
docker compose up -d
```

### 5. Run data ingestion

```powershell
python ingestion/fetch_weather.py
```

### 6. Run dbt transformations

```powershell
cd dbt/weather_dbt
dbt build
```

## Data Quality

The project includes SQL tests to check weather data quality and uniqueness.

## Author

Data Engineering Engineering Student — Tunisia

---

*Developed for learning and portfolio purposes.*