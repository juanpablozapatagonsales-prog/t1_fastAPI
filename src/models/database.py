import os

from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
if not MONGO_URL:
  raise RuntimeError("La variable de entorno MONGO_URL no está configurada")

client = MongoClient(MONGO_URL, serverSelectionTimeoutMS=3000)
db = client.data_ap
collection = db.trainee

try:
  client.server_info()
  client.admin.command("ping")
  print("conexion exitosa con MongoDB")
except (ConnectionFailure, ServerSelectionTimeoutError) as e:
  print(f"error al conectar a MongoDB : {e}")
