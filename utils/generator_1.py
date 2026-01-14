# utils/generator.py
import os
import random
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

from config import DATA_DIR
from utils.logger import logger


def random_date(start: datetime, end: datetime) -> datetime:
    delta = end - start
    random_days = random.randrange(delta.days + 1)
    return start + timedelta(days=random_days)


def generate_synthetic_dataset(
    n_rows: int = 1000,
    output_filename: str = "synthetic_data.csv",
    seed: int = 42
) -> pd.DataFrame:
    random.seed(seed)
    np.random.seed(seed)

    logger.info(f"Generating synthetic dataset with {n_rows} rows")

    channels = [
        "vc_ru", "meduzaio", "overhear", "rian_ru", "finanzru",
        "fun_channel", "it_geeks", "crypto_news", "sport_hub", "lifestyle_daily"
    ]

    start = datetime(2024, 1, 1)
    end = datetime(2025, 12, 31)

    rows = []
    for _ in range(n_rows):
        cpm = np.round(np.random.uniform(50, 800), 2)
        channel = random.choice(channels)
        date = random_date(start, end)

        base = 1000 + cpm * np.random.uniform(5, 20)

        channel_factor = {
            "vc_ru": 1.5,
            "meduzaio": 1.4,
            "overhear": 1.2,
            "rian_ru": 1.3,
            "finanzru": 1.1
        }.get(channel, 1.0)

        dow = date.weekday()
        season_factor = 1.1 if dow >= 5 else 1.0

        views = base * channel_factor * season_factor
        views = max(100, np.random.normal(views, views * 0.3))

        rows.append({
            "CPM": cpm,
            "CHANNEL_NAME": channel,
            "DATE": date.strftime("%Y-%m-%d"),
            "VIEWS": int(views)
        })

    df = pd.DataFrame(rows)
    output_path = os.path.join(DATA_DIR, output_filename)
    df.to_csv(output_path, index=False)

    logger.info(f"Synthetic dataset saved to {output_path}")
    return df


def generate_synthetic_channels_metrics(
    channels: list[str] | None = None,
    output_filename: str = "channels_features.csv",
    seed: int = 42
) -> pd.DataFrame:
    """
    Генерирует синтетические метрики каналов (аналог TgStat).
    """
    random.seed(seed)
    np.random.seed(seed)

    if channels is None:
        channels = [
            "vc_ru", "meduzaio", "overhear", "rian_ru", "finanzru",
            "fun_channel", "it_geeks", "crypto_news", "sport_hub", "lifestyle_daily"
        ]

    logger.info(f"Generating synthetic channel metrics for {len(channels)} channels")

    categories = ["business", "news", "finance", "entertainment", "it", "sports", "lifestyle", "crypto"]

    rows = []
    for ch in channels:
        subs = int(np.random.lognormal(mean=10, sigma=0.8))  # ~ 20k–200k+
        er = np.round(np.random.uniform(3, 20), 2)           # 3–20%
        avg_post_reach = int(subs * np.random.uniform(0.2, 0.9))
        growth_30d = np.round(np.random.uniform(-5, 25), 2)  # -5%..+25%
        cpl = np.round(np.random.uniform(0.2, 5.0), 2)       # условный CPL
        ads_count = int(np.random.uniform(5, 80))
        posting_freq = np.round(np.random.uniform(0.3, 5.0), 2)  # постов/день
        category = random.choice(categories)

        rows.append({
            "CHANNEL_NAME": ch,
            "SUBSCRIBERS": subs,
            "ER": er,
            "AVG_POST_REACH": avg_post_reach,
            "CATEGORY": category,
            "GROWTH_30D": growth_30d,
            "CPL": cpl,
            "ADS_COUNT": ads_count,
            "POSTING_FREQUENCY": posting_freq
        })

    df = pd.DataFrame(rows)
    output_path = os.path.join(DATA_DIR, output_filename)
    df.to_csv(output_path, index=False)

    logger.info(f"Synthetic channel metrics saved to {output_path}")
    return df
