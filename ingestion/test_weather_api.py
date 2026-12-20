
import requests

# URL de l'API
url = "https://api.open-meteo.com/v1/forecast"

# Paramètres de la requête
params = {
    "latitude": 34.7406,
    "longitude": 10.7603,
    "current": [
        "temperature_2m",
        "relative_humidity_2m",
        "apparent_temperature",
        "is_day",
        "precipitation",
        "wind_speed_10m"
    ],
    "timezone": "Africa/Tunis"
}

# Envoyer la requête
response = requests.get(url, params=params, timeout=30)

# Vérifier la réponse
response.raise_for_status()

# Convertir la réponse JSON en dictionnaire Python
weather_data = response.json()

print("Réponse reçue avec succès !")
print("Ville : Sfax")
print("Données météorologiques :")
print(weather_data["current"])
