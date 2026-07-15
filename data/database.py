from pymongo import MongoClient, errors
from pathlib import Path
import json
import os


"""Watch this video - https://www.youtube.com/watch?v=bBA9rUdqmgY"""
class database:
    def __init__(self):
        self.name = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
        self.db_name = os.getenv("MONGO_DB_NAME", "my_new_database")
        self.client = None
        self.db = None


    # Connects to MongoDB server
    def connect(self):
        if not self.client:
            try:
                self.client = MongoClient(self.name)
                print(f"CLIENT: {self.client}")
                self.db = self.client[self.db_name]
                print(f"DB: {self.db}")
                print(f"Successfully connected to database {self.db_name}")
            except:
                print(f"Failed to connect to database:")
        return self.db

    # Obtains data from json file
    def json_data(self, file = Path(__file__).resolve().parent / "bank_state.json"):
        if not file: 
            print(f"Could not find file {file}")
        self.connect()

        with open(file, "r", encoding='utf-8') as f:
            json_obj = f.read()
        data = json.loads(json_obj)
        print(f"PROCESSING DATA FOR {list(data.keys())}")
        
        # processes customers class
        if "customers" in data and data["customers"]:
            customer_collection = self.db["customers"]

            # Deletes and re-writes data from collection
            customer_collection.drop()

            # make customer_id the primary key in the mongodb
            customers_to_insert = []
            for key in data["customers"]:
                key["_id"] = key["customer_id"]
                del key["customer_id"]
                print(key)
                customers_to_insert.append(key)


            print(f"CUSTOMERS TO INSERT {customers_to_insert}")
            result_cust = customer_collection.insert_many(customers_to_insert)
            
            

            print(f"Inserted {len(result_cust.inserted_ids)} customers.")


        # processes accounts class
        if "accounts" in data and data["accounts"]:
            account_collection = self.db["accounts"]

            # Deletes and re-writes data from collection
            account_collection.drop()

            #Change drop function to something that correctly handles addition and deletion of customers/accounts


            result_acct = account_collection.insert_many(data["accounts"])
            print(f"Inserted {len(result_acct.inserted_ids)} accounts.")
        
        print("Database has successfully obtained json data")
    
    # closes the client successfully
    def close(self):
        self.client.close()
        print("Connection closed.")


if __name__ == "__main__":
    db_manager = database()
    try: 
        db_manager.json_data()
    except Exception as e:
        import traceback
        print("Failed :(")
        traceback.print_exc()
    finally:
        db_manager.close()

