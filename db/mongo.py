from pymongo import MongoClient
import os


client = MongoClient(os.getenv("MONGO_URI"))
db = client["mydb"]


user_collection = db["users"]
match_collection = db["matches"]
