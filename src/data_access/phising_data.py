import sys
from typing import List
from pymongo import MongoClient
import numpy as np
import pandas as pd
import os
from src.exception import CustomException


class PhisingData:
    """
    This class helps to export entire mongo db record as pandas dataframe
    """

    def __init__(self, database_name: str):
        try:
            self.database_name = database_name
            # MongoDB URL from environment variable OR fallback
            self.mongo_url = os.getenv("MONGO_DB_URL", "mongodb://localhost:27017")
        except Exception as e:
            raise CustomException(e, sys)

    def get_collection_names(self) -> List[str]:
        try:
            mongo_db_client = MongoClient(self.mongo_url)
            collection_names = mongo_db_client[self.database_name].list_collection_names()
            return collection_names
        except Exception as e:
            raise CustomException(e, sys)

    def get_collection_data(self, collection_name: str) -> pd.DataFrame:
        try:
            mongo_connection = MongoClient(self.mongo_url)[self.database_name][collection_name]
            data = list(mongo_connection.find())
            df = pd.DataFrame(data)

            if "_id" in df.columns.to_list():
                df = df.drop(columns=["_id"])
            df = df.replace({"na": np.nan})
            return df
        except Exception as e:
            raise CustomException(e, sys)

    def export_collections_as_dataframe(self):
        try:
            collections = self.get_collection_names()
            for collection_name in collections:
                df = self.get_collection_data(collection_name=collection_name)
                yield collection_name, df
        except Exception as e:
            raise CustomException(e, sys)
