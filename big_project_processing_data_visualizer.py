# processing/data_visualizer.py

import matplotlib.pyplot as plt
from logger import logger
import os

def visualize_data(df, output_dir):
    logger.info("Visualizing data.")
    for col in df.select_dtypes(include='number').columns:
        plt.figure()
        df[col].hist(bins=30)
        plt.title(f'Distribution of {col}')
        plot_path = os.path.join(output_dir, f"{col}_hist.png")
        plt.savefig(plot_path)
        plt.close()
        logger.info(f"Saved histogram for {col} at {plot_path}")