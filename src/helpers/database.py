from pymongo import MongoClient
import os

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://root:password@mongodb:27017")

client: MongoClient = None
db = None

def connect_db():
    global client, db
    client = MongoClient(MONGODB_URI)
    db = client.graphql_tutorial
    client.server_info()  # Test connection
    print("Connected to MongoDB")

def disconnect_db():
    global client
    if client:
        client.close()
    print("Disconnected from MongoDB")

def get_db():
    return db