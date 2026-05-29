from src.data.load_data import load_datasets
from src.data.profiling import dataset_overview

datasets = load_datasets()

for name, df in datasets.items():
    dataset_overview(df, name)