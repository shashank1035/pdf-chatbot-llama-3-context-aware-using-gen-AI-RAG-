# processing/data_analyzer.py

import pandas as pd
from logger import logger

def analyze_data(df):
    logger.info("Analyzing data: basic statistics.")
    summary = df.describe(include='all')
    logger.info("Analysis complete.")
    return summary