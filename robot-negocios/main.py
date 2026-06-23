
import os
from dotenv import load_dotenv
from airtable import Airtable

load_dotenv()

# Obtenemos los datos desde el archivo .env
api_key = os.getenv('AIRTABLE_API_KEY')
base_id = os.getenv('AIRTABLE_BASE_ID')
table_name = os.getenv('AIRTABLE_TABLE_NAME')

def guardar_lead(nombre, email):
    try:
        airtable = Airtable(base_id, table_name, api_key)
        # Aquí usamos exactamente los nombres de campo que configuró Nexus
        airtable.insert({'Nombre': nombre, 'Email': email})
        print(f"Éxito: {nombre} registrado en {table_name}")
    except Exception as e:
        print(f"Error en la conexión: {e}")

if __name__ == "__main__":
    print("Probando conexión con Tbl_Robot_Negocios...")
    guardar_lead("Gabriel Ramírez", "contacto@robot.com")
