import logging
from datetime import datetime
import os

log_dir = "Logs"
os.makedirs(log_dir, exist_ok=True)

# Create a log file with current timestamp prefix 
timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
log_file_name = f"{timestamp}_assignment_log.log"

logging.basicConfig(
    filename=os.path.join(log_dir, log_file_name),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_info(message):
    logging.info(message)

def log_warning(message):
    logging.warning(message)    

def log_error(message):
    logging.error(message)