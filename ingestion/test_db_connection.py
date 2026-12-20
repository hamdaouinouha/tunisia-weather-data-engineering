
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# Charger les variables du fichier .env
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)

# Récupérer les paramètres de connexion
connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME"),
)

# Créer la connexion
engine = create_engine(connection_url)

try:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT current_database(), current_user")
        )
        database, user = result.fetchone()

        print("Connexion réussie !")
        print("Base de données :", database)
        print("Utilisateur :", user)

except Exception as error:
    print("Erreur de connexion :", error)

finally:
    engine.dispose()
