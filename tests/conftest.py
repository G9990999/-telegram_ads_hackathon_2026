# tests/conftest.py
import pandas as pd
import pytest
from datetime import datetime


@pytest.fixture
def sample_df():
    data = {
        "CPM": [100, 200, 300],
        "CHANNEL_NAME": ["ch1", "ch2", "ch3"],
        "DATE": [
            datetime(2025, 1, 1),
            datetime(2025, 1, 2),
            datetime(2025, 1, 3),
        ],
        "VIEWS": [1000, 2000, 3000],
    }
    return pd.DataFrame(data)
