import os
import sys
import pandas as pd
from src.Airbnb.logger import logging
from src.Airbnb.exception import customexception
from sklearn.model_selection import train_test_split
from dataclasses import dataclass
from pathlib import Path

# Project root, resolved relative to this file -> works on Windows/Linux/Mac/Docker
BASE_DIR = Path(__file__).resolve().parents[3]
SOURCE_DATA_PATH = BASE_DIR / "Notebook_Experiments" / "Data" / "Airbnb_Data.csv"


@dataclass
class DataIngestionConfig:
    raw_data_path: str = os.path.join("Artifacts", "raw_data.csv")
    train_data_path: str = os.path.join("Artifacts", "train_data.csv")
    test_data_path: str = os.path.join("Artifacts", "test_data.csv")


class DataIngestion:
    def __init__(self):
        self.ingestion_config = DataIngestionConfig()

    def initiate_data_ingestion(self):
        logging.info("Data ingestion started")
        try:
            data = pd.read_csv(SOURCE_DATA_PATH)
            logging.info("Read the data from %s", SOURCE_DATA_PATH)

            os.makedirs(os.path.dirname(self.ingestion_config.raw_data_path), exist_ok=True)
            data.to_csv(self.ingestion_config.raw_data_path, index=False)
            logging.info("Created the raw data file")

            logging.info("Splitting the data into train and test")
            train_data, test_data = train_test_split(data, test_size=0.2, random_state=42)
            logging.info("Data splitting is done")

            train_data.to_csv(self.ingestion_config.train_data_path, index=False)
            test_data.to_csv(self.ingestion_config.test_data_path, index=False)
            logging.info("Created the train and test data files")
            logging.info("Data ingestion completed")

            # NOTE: returns (train_path, test_path) in that order -
            # callers must unpack in this exact order.
            return (
                self.ingestion_config.train_data_path,
                self.ingestion_config.test_data_path,
            )
        except Exception as e:
            logging.info("Exception occurred while ingesting the data")
            raise customexception(e, sys)
