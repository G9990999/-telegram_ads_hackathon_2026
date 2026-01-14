# tests/test_property_based.py
import pandas as pd
from datetime import datetime

from hypothesis import given, settings, HealthCheck
from hypothesis.extra.pandas import data_frames, column, range_indexes
from hypothesis import strategies as st

from utils.util import add_time_features
from utils.validation import validate_dataframe
from utils.generator import inject_cpm_anomalies, inject_views_anomalies


def df_strategy():
    """
    Генерация DataFrame через hypothesis.extra.pandas.
    Это гарантирует одинаковую длину всех колонок.
    """
    return data_frames(
        columns=[
            column("CPM", elements=st.floats(min_value=0.01, max_value=5000)),
            column("CHANNEL_NAME", elements=st.text(min_size=1, max_size=10)),
            column(
                "DATE",
                elements=st.datetimes(
                    min_value=datetime(2020, 1, 1),
                    max_value=datetime(2030, 12, 31)
                )
            ),
            column("VIEWS", elements=st.integers(min_value=0, max_value=10_000_000)),
        ],
        index=range_indexes(min_size=5, max_size=30)
    )


@settings(
    max_examples=20,
    suppress_health_check=[HealthCheck.too_slow]
)
@given(df=df_strategy())
def test_add_time_features_property(df):
    original_columns = set(df.columns)
    df2 = add_time_features(df, date_col="DATE")

    assert original_columns.issubset(df2.columns)
    assert "day_of_week" in df2.columns
    assert "month" in df2.columns
    assert "is_weekend" in df2.columns
    assert set(df2["is_weekend"].unique()).issubset({0, 1})


@settings(
    max_examples=20,
    suppress_health_check=[HealthCheck.too_slow]
)
@given(df=df_strategy())
def test_validate_dataframe_property(df):
    result = validate_dataframe(df, name="random_df")
    assert isinstance(result, bool)


@settings(
    max_examples=20,
    suppress_health_check=[HealthCheck.too_slow]
)
@given(df=df_strategy())
def test_anomaly_generators_preserve_columns(df):
    cols_before = set(df.columns)
    df_cpm = inject_cpm_anomalies(df, fraction=0.2)
    df_views = inject_views_anomalies(df_cpm, fraction=0.2)
    assert cols_before == set(df_views.columns)
