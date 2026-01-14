# tests/test_utils.py
import pandas as pd
from datetime import datetime

from utils.util import add_time_features
from utils.validation import validate_dataframe


def test_add_time_features(sample_df):
    df = sample_df.copy()
    df = add_time_features(df, date_col="DATE")

    assert "day_of_week" in df.columns
    assert "month" in df.columns
    assert "is_weekend" in df.columns

    # Проверка типов
    assert df["day_of_week"].dtype == "int64" or df["day_of_week"].dtype == "int32"
    assert df["is_weekend"].isin([0, 1]).all()


def test_validate_dataframe_ok(sample_df):
    assert validate_dataframe(sample_df, name="sample") is True


def test_validate_dataframe_missing_column():
    df = pd.DataFrame({
        "CPM": [100],
        "CHANNEL_NAME": ["ch1"],
        "DATE": [datetime(2025, 1, 1)],
        # "VIEWS" отсутствует
    })
    assert validate_dataframe(df, name="broken") is False
