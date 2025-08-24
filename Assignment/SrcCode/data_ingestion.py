import os
import glob
import pandas as pd
import lib.logger as logger
from lib.ingestion_engine import data_ingestion
from lib.DB_core_util import Database_core
from lib.data_validator import validate_dataframe_with_pandas, create_file_path

def ingest_data():
    ingestion_frx = data_ingestion()

    ingestion_frx.sql_src_ingestion(table="CustomerData")
    ingestion_frx.csv_src_ingestion()


def validate_ingested_data():
    csv_source_path = "data\LandingZone"
    try:
        csv_files = glob.glob(os.path.join(csv_source_path, '*.csv'))
        csv_dataframe = []
        for file in csv_files:
            df = pd.read_csv(file)
            csv_dataframe.append(df)
        combined_df = pd.concat(csv_dataframe, ignore_index=True)
        validate_dataframe_with_pandas(combined_df)
    except Exception as e:
        logger.log_error(f"CSV ingestion failed: {e}") 

if __name__ == "__main__":
    ingest_data()
    validate_ingested_data()