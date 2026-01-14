import pandas as pd
import os
from config import DATA_DIR, ALL_DATA_FILE, CHANNELS_FILE
from utils.logger import logger

"""
    Добавляет временные признаки:
    - day_of_week
    - month
    - is_weekend
    Загружает основной датасет и датасет с метриками каналов.
    Возвращает: df, channels_df
    """

def add_time_features(df: pd.DataFrame, date_col="DATE") -> pd.DataFrame:
    df = df.copy()
    df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
    df = df.dropna(subset=[date_col])
    df["day_of_week"] = df[date_col].dt.dayofweek
    df["month"] = df[date_col].dt.month
    df["is_weekend"] = df["day_of_week"].isin([5, 6]).astype(int)
    return df


def load_main_and_channels(all_data_filename=ALL_DATA_FILE, channels_filename=CHANNELS_FILE):
    df = pd.read_csv(os.path.join(DATA_DIR, all_data_filename))
    channels_df = pd.read_csv(os.path.join(DATA_DIR, channels_filename))
    logger.info("Loaded main and channel datasets")
    return df, channels_df
