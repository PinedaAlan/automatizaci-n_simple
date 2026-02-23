import requests
from bs4 import BeautifulSoup

def obtener_precio_accion(consulta):
    # Buscamos en Yahoo Finance (mucho más estable para scraping que Google)
    url = f"https://finance.yahoo.com/quote/{consulta.upper()}"
    headers = {"User-Agent": "Mozilla/5.0"}
    
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Selector para el precio en Yahoo Finance
        precio = soup.find('fin-streamer', {'data-field': 'regularMarketPrice'}).text
        
        return f"El precio de la acción de {consulta.upper()} es ${precio} USD."
    except Exception:
        return "No pude encontrar el ticker. Intenta con las siglas (ej: TSLA, AAPL, MSFT)."