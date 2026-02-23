import requests

def obtener_clima(consulta):
    # Usamos una API gratuita de clima que no bloquea peticiones
    try:
        # Primero buscamos las coordenadas de la ciudad (Geocoding)
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={consulta}&count=1&language=es&format=json"
        geo_res = requests.get(geo_url).json()
        
        if not geo_res.get("results"):
            return "No encontré esa ciudad."
        
        data = geo_res["results"][0]
        lat, lon = data["latitude"], data["longitude"]
        nombre = data["name"]

        # Obtenemos el clima real
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        weather_res = requests.get(weather_url).json()
        temp = weather_res["current_weather"]["temperature"]
        
        return f"La temperatura actual en {nombre} es de {temp}°C."
    except Exception:
        return "Error al conectar con el servicio de clima."