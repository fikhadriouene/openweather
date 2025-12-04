# Exercice 5 - API Météo
# Objectif : Récupérer et comparer la météo de plusieurs villes

# Prérequis : Compte OpenWeatherMap avec API key
import pandas as pd
import requests
import os
from dotenv import load_dotenv


load_dotenv()

# Récupération de la clé d'API depuis les variables d'environnement.
# Cela évite de mettre la clé en dur dans le code.
API_KEY = os.getenv('OPENWEATHER_API_KEY')

# URL de base de l'API OpenWeather (version "Current Weather Data").
BASE_URL = 'https://api.openweathermap.org/data/2.5'

# Ville pour laquelle on souhaite la météo.

# Construction de l'URL complète pour la météo actuelle.
url = f'{BASE_URL}/weather'

# Paramètres de la requête :
# - q      : nom de la ville
# - appid  : clé d'API
# - units  : "metric" pour avoir la température en °C
# - lang   : "fr" pour avoir les descriptions en français


# Tâches 
#     1. Définir une liste de 10 villes françaises 
villes = [
    ("Paris", 48.8566, 2.3522),
    ("Marseille", 43.2965, 5.3698),
    ("Lyon", 45.7640, 4.8357),
    ("Toulouse", 43.6047, 1.4442),
    ("Nice", 43.7102, 7.2620),
    ("Nantes", 47.2184, -1.5536),
    ("Strasbourg", 48.5734, 7.7521),
    ("Montpellier", 43.6108, 3.8767),
    ("Bordeaux", 44.8378, -0.5792),
    ("Lille", 50.6292, 3.0573)
]


#     2. Pour chaque ville, récupérer : 
#     - Température actuelle 
#     - Température ressentie 
#     - Humidité - Description 
data = []
for v in villes :    
    params = {
        'q': v[0],
        'appid': API_KEY,
        'units': 'metric',
        'lang': 'fr'
    }
# Appel HTTP GET vers l'API.
    response = requests.get(url, params=params)
    data.append(response.json())
# Conversion de la réponse en JSON.
# data = response.json()
print(data)

#     3. Créer un DataFrame avec ces informations 
df = pd.DataFrame(data)

#4. Identifier la ville la plus chaude et la plus froide

tab_temp =[]
for i,d in enumerate(data) :
    nom = data[i]['name']
    temp = data[i]['main']['temp']
    print(f"temperature à {nom} : {temp}")
    tab_temp.append({"name" : nom, "temp" : temp})
les_temp = pd.DataFrame(tab_temp)

print(les_temp)
print(les_temp[["name", "temp"]].nlargest(1, "temp"))
print(les_temp[["name", "temp"]].nsmallest(1, "temp"))
#     5. Calculer la température moyenne 
print(les_temp["temp"].mean())
#     6. Sauvegarder dans meteo_villes.csv 

#     7. Bonus : Ajouter une gestion d'erreur si une ville n'est pas trouvée

# print(f"Météo à {ville} :")
# print(f"Température : {data[0]['main']['temp']}°C")
# print(f"Ressenti : {data[0]['main']['feels_like']}°C")
# print(f"Description : {data[0]['weather'][0]['description']}")
# print(f"Humidité : {data[0]['main']['humidity']}%")