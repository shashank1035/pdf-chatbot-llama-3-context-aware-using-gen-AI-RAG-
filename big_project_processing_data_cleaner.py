# processing/data_cleaner.py

from logger import logger

def clean_data(df):
    logger.info("Cleaning data: dropping NaNs and duplicates.")
    df = df.dropna()
    df = df.drop_duplicates()
    logger.info(f"Cleaned data. Remaining rows: {len(df)}")
    return df