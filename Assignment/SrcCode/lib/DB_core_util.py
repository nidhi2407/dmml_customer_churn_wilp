import pyodbc
import pandas as pd
import numpy as np
import logging

class Database_core:
    def __init__(self):
        self.server = 'localhost\SQLEXPRESS02'
        self.database = 'CustomerChurn'
        self.source_table = 'CustomerData' 
        self.transformed_data_table = 'TransformedCustomers'
         # Build connection string
        self.conn_str = (
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={self.server};DATABASE={self.database};Trusted_Connection=yes;"
        )

    def convert_value(self, val):
        if pd.isna(val):
            return None
        elif isinstance(val, (np.integer, int)):
            return int(val)
        elif isinstance(val, (np.floating, float)):
            return float(val)
        else:
            return val  # fallback for str or already native

    def write_to_db(self, df, table_name):
        try:
            # Connect to SQL Server
            conn = pyodbc.connect(self.conn_str)
            cursor = conn.cursor()

            # Prepare insert statement
            columns = df.columns.tolist()
            placeholders = ", ".join(["?"] * len(columns))
            column_str = ", ".join(columns)
            insert_sql = f"INSERT INTO {table_name} ({column_str}) VALUES ({placeholders})"

            # Convert DataFrame to list of tuples
            data = [tuple(self.convert_value(val) for val in row) for row in df.to_numpy()]

            # Execute batch insert
            cursor.executemany(insert_sql, data)
            conn.commit()
            cursor.close()
            conn.close()

            logging.info(f"Inserted {len(data)} rows into {table_name}")
            print(f"Inserted {len(data)} rows into SQL Server table: {table_name}")

        except Exception as e:
            logging.error(f"Insert failed: {e}")
            print(f"Insert failed: {e}")

    
    def fetch_db_data(self, table_name):
        try:
            # Connect to SQL Server
            conn = pyodbc.connect(self.conn_str)
            query = f"SELECT * FROM {table_name}"
            df = pd.read_sql(query, conn)
            conn.close()
            logging.info(f"Fetched {len(df)} rows from {table_name}")
            print(f"Fetched {len(df)} rows from SQL Server table: {table_name}")
            return df
        except Exception as e:
            logging.error(f"Data fetch failed: {e}")
            print(f"Data fetch failed: {e}")
            return pd.DataFrame()
