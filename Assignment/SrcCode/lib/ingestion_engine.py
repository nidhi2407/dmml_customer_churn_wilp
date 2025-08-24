import os
import pyodbc
import pandas as pd
import glob
import shutil
from datetime import datetime
from lib.DB_core_util import Database_core
from lib.logger import log_info, log_error

class data_ingestion:
    def __init__(self):
        landing_zone = "data\LandingZone"
        datestamp = datetime.now().strftime('%Y%m%d')
        db_ingestion_file_name = f"{datestamp}_ingested_from_DB_src.csv"
        csv_ingestion_file_name = f"{datestamp}_ingested_from_CSV_src.csv"
        self.csv_source_path = "data\CSVSource"
        self.archive_path = "data\Archive"
        self.DB_output_path=os.path.join(landing_zone, db_ingestion_file_name)
        self.CSV_output_path=os.path.join(landing_zone, csv_ingestion_file_name)

    def sql_src_ingestion(self, table):
        try:
            db_core = Database_core()
            df = db_core.fetch_db_data(table)
            os.makedirs(os.path.dirname(), exist_ok=True)
            df.to_csv(self.DB_output_path, index=False)
            log_info(f"SQL ingestion successful: from {table}")
        except Exception as e:
            log_error(f"SQL ingestion failed: {e}")

    def csv_src_ingestion(self):
        try:
            csv_files = glob.glob(os.path.join(self.csv_source_path, '*.csv'))
            csv_dataframe = []
            for file in csv_files:
                df = pd.read_csv(file)
                csv_dataframe.append(df)
                shutil.move(file, os.path.join(self.archive_path, os.path.basename(file)))
            os.makedirs(os.path.dirname(self.CSV_output_path), exist_ok=True)
            combined_df = pd.concat(csv_dataframe, ignore_index=True)
            combined_df.to_csv(self.CSV_output_path, index=False)
            log_info(f"CSV ingestion successful: from {self.csv_source_path}")
        except Exception as e:
            log_error(f"CSV ingestion failed: {e}")            
            