import os
from functools import lru_cache
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = os.path.join(BASE_DIR, 'crime_dataset_india.csv')


@lru_cache(maxsize=1)
def load_dataset():
    """Load dataset with caching. Raises FileNotFoundError if CSV missing."""
    if not os.path.exists(CSV_PATH):
        raise FileNotFoundError(f"Dataset not found at {CSV_PATH}")
    df = pd.read_csv(CSV_PATH)
    return df


def city_counts(df=None):
    df = df or load_dataset()
    return df['City'].value_counts()


def extract_years(df=None):
    df = df or load_dataset()
    if 'Date Reported' in df.columns:
        df = df.copy()
        df['Date Reported'] = pd.to_datetime(df['Date Reported'], errors='coerce')
        df['Year'] = df['Date Reported'].dt.year
        return df
    return df
