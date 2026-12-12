import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

client = MongoClient(os.environ["MONGODB_URI"])

db = client["demo"]

products = db["products"]
reviews = db["reviews"]
api_logs = db['api_logs']

products.create_index("sku", unique=True)