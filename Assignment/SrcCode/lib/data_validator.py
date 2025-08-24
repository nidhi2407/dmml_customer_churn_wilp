import pandas as pd
import os
import logging
from datetime import datetime

def create_file_path(path_type="report"):
    if path_type == "report":
        file_name = datetime.now().strftime('%Y%m%d') + "_pandas_validation_report.csv"
        dir_path = "Reports"
    elif path_type == "model":
        dir_path = "Models"
    else:
        file_name = datetime.now().strftime('%Y%m%d') + "_TransformedCustomers.csv"       
        dir_path = "Data\Datalake\ProcessedData"

    # Get the absolute path of the module
    base_dir = os.path.dirname(os.path.abspath(__file__))
    target_path = os.path.join(base_dir, "..\..", dir_path, file_name)

    # Normalize and save
    target_path = os.path.normpath(target_path)
    return target_path

def validate_dataframe_with_pandas(df):
    report_path = create_file_path(path_type="report")
    print(f"Report will be saved to: {report_path}")
    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    
    try:
        issues = []
        # 1. Missing values
        # Added 'test_missing_col' to test missing column scenario
        for col in ["CustomerID", "Age", "Gender", "Tenure", "Usage_Frequency", "Support_Calls", "Payment_Delay", "Subscription_Type", "Contract_Length", "Total_Spend", "Last_Interaction", "Churn", "test_missing_col"]:
            if col in df.columns:
                missing_count = df[col].isnull().sum()
                if missing_count > 0:
                    issues.append(["Missing Values", col, missing_count, "Impute or remove rows"])
                    logging.warning(f"{missing_count} missing values in column '{col}'")
                else:
                    logging.info(f"No missing values in column '{col}'")
                    print(f"No missing values in column '{col}'")
            else:
                issues.append(["Missing Column", col, "Column not found", "Check data source"])
                logging.error(f"Column '{col}' not found in DataFrame")

        # 2. Type validation
        expected_types = {
            "CustomerID": "int64",
            "Age": "int64",
            "Gender": "object",
            "Tenure": "int64",
            "Usage_Frequency": "int64",
            "Support_Calls": "int64",
            "Payment_Delay": "int64",
            "Subscription_Type": "object",
            "Contract_Length": "object",
            "Total_Spend": "int64",
            "Last_Interaction": "int64",
            # churn column made as object to test type mismatch
            "Churn": "object"
        }

        for col, expected_type in expected_types.items():
            if col in df.columns:
                actual_type = str(df[col].dtype)
                if actual_type != expected_type:
                    issues.append(["Type Mismatch", col, f"Expected {expected_type}, got {actual_type}", "Convert to correct type"])
                    logging.warning(f"Type mismatch in column '{col}': expected {expected_type}, got {actual_type}")

        # 3. Range checks
        range_checks = {
            "CustomerID": (0, 65000),
            # Reduced upper limit for Age to 50 to generate out-of-range values
            "Age": (18, 40),
            "Tenure": (0, 72),
            "Usage_Frequency": (0, 30),
            "Support_Calls": (0, 20),   
            "Payment_Delay": (0, 60),
            "Total_Spend": (0, 10000),
            "Last_Interaction": (0, 36)
            }

        for col, (min_val, max_val) in range_checks.items():
            if col in df.columns:
                out_of_range = df[(df[col] < min_val) | (df[col] > max_val)]
                if not out_of_range.empty:
                    issues.append(["Out-of-Range", col, len(out_of_range), "Check and correct values"])
                    logging.warning(f"{len(out_of_range)} out-of-range values in column '{col}'")
                else:
                    logging.info(f"All values in column '{col}' within expected range")
                    print(f"All values in column '{col}' within expected range")

        # 4. Duplicate rows
        dupes = df.duplicated().sum()
        if dupes > 0:
            issues.append(["Duplicate Rows", "All", dupes, "Remove duplicates"])
            logging.warning(f"{dupes} duplicate rows found")
        else:
            logging.info("No duplicate rows found")
            print("No duplicate rows found")

        # Save report
        print(f"Validation complete. Report saved to: {report_path}")
        report_df = pd.DataFrame(issues, columns=["Issue", "Column", "Details", "Resolution"])
        report_df.to_csv(report_path, index=False)
        logging.info(f"Validation report saved to {report_path}")
        print(f"Validation complete. Report saved to: {report_path}")

    except Exception as e:
        logging.error(f"Validation failed: {e}")
        print(f"Validation failed: {e}")