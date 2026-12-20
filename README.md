# Tunisia Weather Data Engineering Platform

An end-to-end Data Engineering project that collects weather data from 24 Tunisian cities using the Open-Meteo API, stores it in PostgreSQL, transforms it with dbt, orchestrates workflows with Apache Airflow, and visualizes the results through Power BI.

## Project Architecture

**Open-Meteo API → Python Ingestion → PostgreSQL → dbt → Apache Airflow → Power BI**

## Technologies

- **Python** — Data extraction and ingestion
- **Open-Meteo API** — Weather data source
- **PostgreSQL** — Data storage
- **Docker** — Database containerization
- **dbt Core** — Data transformation and data quality testing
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
git clone https://github.com/hamdaouinouha/tunisia-weather-data-engineering.git
cd tunisia-weather-data-engineering
```

### 2. Configure environment variables

Create a `.env` file by copying `.env.example`:

```powershell
Copy-Item .env.example .env
```

Update the environment variables in `.env` with your local database configuration.

**Important:** Never commit or publish your `.env` file or database credentials.

### 3. Install Python dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 4. Start PostgreSQL with Docker

```powershell
docker compose up -d
```

### 5. Run data ingestion

```powershell
python ingestion/fetch_weather.py
```

### 6. Run dbt transformations

Configure your dbt profile using your local PostgreSQL credentials, then run:

```powershell
cd dbt/weather_dbt
dbt build
```

## Data Quality

The project includes SQL tests to validate weather data quality and ensure data uniqueness.

## Author

**Data Engineering Student — Tunisia**

---

*Developed for learning and portfolio purposes.*
## Dashboard Screenshots

### Overview
![Overview Dashboard](dashboard/screenshots/overview.png)

### Cities
![Cities Dashboard](dashboard/screenshots/cities.png)

### Trends
![Trends Dashboard](dashboard/screenshots/trends.png)
