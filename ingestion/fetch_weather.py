
import os
from pathlib import Path

import requests
import pandas as pd

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL as SQLAlchemyURL


# ==========================================
# 1. CONFIGURATION DES VILLES TUNISIENNES
# ==========================================

cities = {
    "Tunis": (36.8065, 10.1815),
    "Ariana": (36.8625, 10.1956),
    "Ben Arous": (36.7531, 10.2189),
    "Manouba": (36.8101, 10.0865),
    "Nabeul": (36.4513, 10.7357),
    "Zaghouan": (36.4029, 10.1429),
    "Bizerte": (37.2744, 9.8739),
    "Beja": (36.7256, 9.1817),
    "Jendouba": (36.5011, 8.7802),
    "Le Kef": (36.1742, 8.7049),
    "Siliana": (36.0849, 9.3708),
    "Sousse": (35.8256, 10.6084),
    "Monastir": (35.7643, 10.8113),
    "Mahdia": (35.5047, 11.0622),
    "Sfax": (34.7406, 10.7603),
    "Kairouan": (35.6781, 10.0963),
    "Kasserine": (35.1676, 8.8365),
    "Sidi Bouzid": (35.0382, 9.4858),
    "Gabes": (33.8815, 10.0982),
    "Medenine": (33.3549, 10.5055),
    "Tataouine": (32.9297, 10.4518),
    "Gafsa": (34.4250, 8.7842),
    "Tozeur": (33.9197, 8.1335),
    "Kebili": (33.7044, 8.9690)
}


# ==========================================
# 2. EXTRACTION DES DONNEES METEO
# ==========================================

url = "https://api.open-meteo.com/v1/forecast"

weather_variables = [
    "temperature_2m",
    "relative_humidity_2m",
    "apparent_temperature",
    "precipitation",
    "wind_speed_10m"
]

weather_records = []

for city, coordinates in cities.items():

    latitude, longitude = coordinates

    print(f"Récupération des données de {city}...")

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": weather_variables,
        "timezone": "Africa/Tunis"
    }

    response = requests.get(
        url,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    weather_data = response.json()
    current_weather = weather_data["current"]

    record = {
        "city": city,
        "latitude": latitude,
        "longitude": longitude,
        "weather_time": current_weather["time"],
        "temperature": current_weather["temperature_2m"],
        "humidity": current_weather["relative_humidity_2m"],
        "apparent_temperature": current_weather["apparent_temperature"],
        "precipitation": current_weather["precipitation"],
        "wind_speed": current_weather["wind_speed_10m"]
    }

    weather_records.append(record)


# ==========================================
# 3. ORGANISATION AVEC PANDAS
# ==========================================

df = pd.DataFrame(weather_records)

print("\n========== RESULTATS METEO ==========")
print(df.to_string(index=False))

print("\nNombre de villes récupérées :", len(df))
print("Collecte terminée avec succès !")


# ==========================================
# 4. CONNEXION A POSTGRESQL
# ==========================================

env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)

connection_url = SQLAlchemyURL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)


# ==========================================
# 5. CREATION DU SCHEMA RAW
# ==========================================

try:

    with engine.begin() as connection:

        connection.execute(
            text("CREATE SCHEMA IF NOT EXISTS raw")
        )

    print("\nSchéma raw prêt.")


    # ==========================================
    # 6. INSERTION SANS DOUBLONS
    # ==========================================

    insert_query = text("""
        INSERT INTO raw.weather_current (
            city,
            latitude,
            longitude,
            weather_time,
            temperature,
            humidity,
            apparent_temperature,
            precipitation,
            wind_speed
        )
        VALUES (
            :city,
            :latitude,
            :longitude,
            :weather_time,
            :temperature,
            :humidity,
            :apparent_temperature,
            :precipitation,
            :wind_speed
        )
        ON CONFLICT (city, weather_time)
        DO UPDATE SET
            latitude = EXCLUDED.latitude,
            longitude = EXCLUDED.longitude,
            temperature = EXCLUDED.temperature,
            humidity = EXCLUDED.humidity,
            apparent_temperature = EXCLUDED.apparent_temperature,
            precipitation = EXCLUDED.precipitation,
            wind_speed = EXCLUDED.wind_speed;
    """)

    with engine.begin() as connection:

        connection.execute(
            insert_query,
            df.to_dict(orient="records")
        )

    print("Données enregistrées ou mises à jour dans PostgreSQL !")
    print("Nombre de villes traitées :", len(df))


except Exception as error:

    print("Erreur pendant le chargement :", error)
    raise

finally:

    engine.dispose()
