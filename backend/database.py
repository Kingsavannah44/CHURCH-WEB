from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "ahava_church")

client = MongoClient(MONGODB_URL)
db = client[DATABASE_NAME]

# Collections
events_collection = db.events
projects_collection = db.projects
ministries_collection = db.ministries
contacts_collection = db.contacts
testimonies_collection = db.testimonies
leadership_collection = db.leadership