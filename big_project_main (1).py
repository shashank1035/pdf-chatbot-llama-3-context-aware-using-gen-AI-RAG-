# main.py

from config import DATASET, SUMMARY, OUTPUT_DIR, REPORT_FILE, REPORT_DIR
from logger import logger

from processing.data_loader import load_data
from processing.data_cleaner import clean_data
from processing.data_analyzer import analyze_data
from processing.data_visualizer import visualize_data

import os

def ensure_dirs():
    for d in [OUTPUT_DIR, REPORT_DIR]:
        if not os.path.exists(d):
            os.makedirs(d)

def save_summary(summary, path):
    logger.info(f"Saving summary to {path}")
    summary.to_csv(path)

def save_report(summary, path):
    logger.info(f"Saving report to {path}")
    with open(path, "w") as f:
        f.write("# Data Analysis Report\n\n")
        f.write("## Summary Statistics\n")
        f.write(summary.to_markdown())

def main():
    ensure_dirs()
    # 1. Load data
    df = load_data()

    # 2. Clean data
    df_clean = clean_data(df)

    # 3. Analyze data
    summary = analyze_data(df_clean)
    save_summary(summary, SUMMARY)

    # 4. Visualize data
    visualize_data(df_clean, OUTPUT_DIR)

    # 5. Save report
    save_report(summary, REPORT_FILE)

    logger.info("End-to-end project completed.")

if __name__ == "__main__":
    main()