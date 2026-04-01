from dotenv import load_dotenv
import os
from pymongo import MongoClient

# ui_style
load_dotenv()

# Database connection configuration
mongo_uri = os.getenv("MONGO_URI")
client = MongoClient(mongo_uri)


# connect to db
try:
    client.admin.command("ping")
    db = client["ich_edit"]
    collection = db["final_project_101025-ptm_Akhmetov_Ruslan"]

    # clean the db
    # collection.delete_many({})

except Exception as e:
    print("Connection failed:", e)


