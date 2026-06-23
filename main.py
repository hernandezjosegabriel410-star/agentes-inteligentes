import os
import requests
import csv
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from datetime import datetime

# Carga de variables de entorno
load_dotenv()

# Configuración de rutas
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)
FILE_PATH = os.path.join(LOG_DIR, "tendencias_stream.csv")

def obtener_datos(url):
    """Consulta básica con headers ligeros para simular tráfico real."""
    headers = {'User-Agent': 'Mozilla/5.0'}
    try:
        respuesta = requests.get(url, headers=headers, timeout=10)
        return BeautifulSoup(respuesta.text, 'html.parser')
    except Exception as e:
        print(f"Error conectando a {url}: {e}")
        return None

def registrar_resultado(titulo, fuente):
    """Guarda los datos en un CSV de forma eficiente."""
    with open(FILE_PATH, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M"), titulo, fuente])

def main():
    # Ejemplo de consulta: Puedes apuntar a APIs de redes sociales o scrapers de noticias
    print("Iniciando exploración de streaming...")
    
    # Aquí iría tu lógica de scraping o consumo de API
    # Ejemplo: analizar una página de noticias de streaming
    # dato = obtener_datos("URL_DE_INTERES")
    
    print("Exploración finalizada. Resultados en /logs")

if __name__ == "__main__":
    main()
