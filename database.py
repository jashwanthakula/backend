import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGODB_URL = os.getenv("DB_URI")

client = MongoClient(MONGODB_URL)

db = client["product_db"]
product_collection = db["products"]