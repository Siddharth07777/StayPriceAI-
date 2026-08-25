import sys
from src.Airbnb.components.Data_ingestion import DataIngestion
from src.Airbnb.components.Data_transformation import DataTransformation
from src.Airbnb.components.Model_trainer import ModelTrainer
from src.Airbnb.exception import customexception
from src.Airbnb.logger import logging


def run_training_pipeline():
    """Runs the full ingestion -> transformation -> training pipeline
    and saves Artifacts/Preprocessor.pkl and Artifacts/Model.pkl.
    """
    try:
        logging.info("Training pipeline started")

        ingestion = DataIngestion()
        train_data_path, test_data_path = ingestion.initiate_data_ingestion()

        transformation = DataTransformation()
        train_arr, test_arr = transformation.initialize_data_transformation(train_data_path, test_data_path)

        trainer = ModelTrainer()
        trainer.initate_model_training(train_arr, test_arr)

        logging.info("Training pipeline completed successfully")
    except Exception as e:
        logging.info("Training pipeline failed")
        raise customexception(e, sys)


if __name__ == "__main__":
    run_training_pipeline()
