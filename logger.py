import logging

import os 

LOG_DIR='loggings'

LOG_FILE_NAME='if-elif-else.log'

os.makedirs(LOG_DIR,exist_ok=True)

log_path=os.path.join(LOG_DIR,LOG_FILE_NAME)

logging.basicConfig(filename=log_path, level=logging.INFO, format = "[ %(asctime)s] %(name)s - %(levelname)s - %(message)s",force=True)

# logging.info('check whether it works or not')