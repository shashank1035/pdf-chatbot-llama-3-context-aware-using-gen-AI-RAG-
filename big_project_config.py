# config.py

import os

BASE_DIR = os.path.dirname(__file__)
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
REPORT_DIR = os.path.join(BASE_DIR, "report")

DATASET = os.path.join(DATA_DIR, "dataset.csv")
SUMMARY = os.path.join(OUTPUT_DIR, "summary.csv")
REPORT_FILE = os.path.join(REPORT_DIR, "report.md")