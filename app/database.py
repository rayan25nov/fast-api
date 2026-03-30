import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

# Load environment variables from your .env file
load_dotenv()

# Get the connection string, defaulting to local MongoDB if not found
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")

# Initialize the async MongoDB client
client = AsyncIOMotorClient(MONGO_URI)

# Connect to a specific database (MongoDB creates this lazily if it doesn't exist)
db = client.fastapi

# Connect to a specific collection within that database
# We will use 'users' for this CRUD practice
user_collection = db.get_collection("users")