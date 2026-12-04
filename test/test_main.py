import os

from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
if not MONGO_URL:
  raise RuntimeError("La variable de entorno MONGO_URL no está configurada")

client = MongoClient(MONGO_URL, serverSelectionTimeoutMS=3000)
db = client.Ambiente703
collection = db.Mesas

nueva_mesa = {
  "name":"Juan pablo",
  "status":"alive",
  "species":"human",
  "gender":"male",
}

collection.insert_one(nueva_mesa)
print("Documento insertado en la coleccion 'Mesas' de la base de datos 'Ambiente703' exitosamente.")

try:
  client.server_info()
  client.admin.command("ping")
  print("conexion exitosa con MongoDB")
except (ConnectionFailure, ServerSelectionTimeoutError) as e:
  print(f"error al conectar a MongoDB : {e}")
finally:
  client.close()
