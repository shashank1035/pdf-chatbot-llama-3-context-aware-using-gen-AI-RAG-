# processing/data_loader.py

import pandas as pd
from config import DATASET
from logger import logger

def load_data():
    logger.info(f"Loading data from {DATASET}")
    try:
        df = pd.read_csv(DATASET)
        logger.info(f"Loaded {len(df)} rows.")
        return df
    except Exception as e:
        logger.error(f"Error loading data: {e}")
        raise