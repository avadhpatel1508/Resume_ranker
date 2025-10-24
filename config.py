import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")
UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", "uploads")
SECRET_KEY = os.getenv("SECRET_KEY")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
resumes_collection = db["resumes"]
