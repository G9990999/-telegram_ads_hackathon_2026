# tests/test_train_model.py
import os
import pandas as pd

from utils.util import add_time_features
from utils.generator import generate_train_dataset, generate_test_dataset
from config import DATA_DIR, ALL_DATA_FILE


def test_all_data_file_exists():
    """
    Если AllData.csv отсутствует — создаём train + test и объединяем.
    """
    path = os.path.join(DATA_DIR, ALL_DATA_FILE)

    if not os.path.exists(path):
        df_train = generate_train_dataset(output_filename="train_data.csv")
        df_test = generate_test_dataset(output_filename="test_data.csv")

        df_all = pd.concat([df_train, df_test], ignore_index=True)
        df_all.to_csv(path, index=False)

    assert os.path.exists(path)


def test_add_time_features_on_real_data():
    """
    Проверяем, что add_time_features работает на реальных данных.
    """
    path = os.path.join(DATA_DIR, ALL_DATA_FILE)
    if not os.path.exists(path):
        return  # если нет данных — пропускаем

    df = pd.read_csv(path)
    assert "DATE" in df.columns

    df = df.dropna(subset=["DATE"]).copy()
    df["DATE"] = pd.to_datetime(df["DATE"], errors="coerce")
    df = df.dropna(subset=["DATE"])

    df2 = add_time_features(df.iloc[:100].copy())

    assert "day_of_week" in df2.columns
    assert "month" in df2.columns
    assert "is_weekend" in df2.columns
