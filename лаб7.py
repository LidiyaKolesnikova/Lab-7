import requests
import json

city_name = 'Sevastopol'
API_KEY = '99543fcf83dd955d992925d2271174a8'

def get_coord(city_name):
    geocoding_URL = (f'http://api.openweathermap.org/geo/1.0/'
                     + f'direct?q={city_name}&limit=1&appid={API_KEY}')
    response = requests.get(geocoding_URL)
    inf = json.loads(response.text)[0]
    return inf['lat'], inf['lon']

def get_data(lat, lon):
    geocoding_URL = (f'https://api.openweathermap.org/data/2.5/'
                     + f'weather?lat={lat}&lon={lon}&appid={API_KEY}')
    response = requests.get(geocoding_URL).json()
    return response

def present_data(data):
    print(f"Погода: {data['weather'][0]['description']}")
    print(f"Температура: {data['main']['temp'] - 273.15:.1f}°C")
    print(f"Влажность: {data['main']['humidity']}%")
    print(f"Давление: {data['main']['pressure']} hPa")

lat, lon = get_coord(city_name)
data = get_data(lat, lon)
present_data(data)




import requests
import json

def get_coord(city_name):
    geocoding_URL = (f'https://rickandmortyapi.com/api/character/{id}')
    response = requests.get(geocoding_URL)
    return response.json()


def present_data(data):
    print(f'name: {data['name']}')
    print(f'status: {data['status']}')
    print(f'gender: {data['gender']}')
    print(f'species: {data['species']}')
    print(f'location: {data['location']['name']}')



for id in range(6,10):
    data = get_coord(id)
    present_data(data)
    print('--------------')