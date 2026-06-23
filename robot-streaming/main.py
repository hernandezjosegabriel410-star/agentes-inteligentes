import os
import requests
from bs4 import BeautifulSoup

def explorar_web():
    # Esta es la URL que el robot va a visitar
    url = "https://www.google.com" 
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    print(f"Robot explorando: {url}...")
    
    try:
        respuesta = requests.get(url, headers=headers)
        soup = BeautifulSoup(respuesta.text, 'html.parser')
        
        # El robot busca los títulos (etiquetas <h1>)
        titulos = soup.find_all('h1')
        
        for i, titulo in enumerate(titulos):
            print(f"Hallazgo {i+1}: {titulo.text.strip()}")
            
    except Exception as e:
        print(f"El robot tuvo un problema: {e}")

if __name__ == "__main__":
    explorar_web()
