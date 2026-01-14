import os
import random
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

from config import DATA_DIR
from utils.logger import logger


def random_date(start, end):
    delta = end - start
    return start + timedelta(days=random.randrange(delta.days + 1))


# ============================================================
# TRAIN DATASET (полный)
# ============================================================

def generate_train_dataset(
    n_rows=3000,
    output_filename="train_data.csv",
    seed=42
):
    random.seed(seed)
    np.random.seed(seed)
    os.makedirs(DATA_DIR, exist_ok=True)

    channels = [
        "tanya_in_france", "relocator_cc", "teleportazia", "spetsialist_visa_support",
        "pitkvch_news", "WonderWorld_WW", "batumi_now", "zagranitsa_info",
        "podorozhnik76", "slavianskiy_forum", "EasyVisa_ru", "limetravelnews",
        "visa4you_uz", "icelandTODAY", "natlanbe"
    ]

    start = datetime(2024, 1, 1)
    end = datetime(2025, 12, 31)

    rows = []
    for ad_id in range(1, n_rows + 1):
        cpm = np.round(np.random.uniform(1.0, 25.0), 2)
        channel = random.choice(channels)
        date = random_date(start, end)

        views = int(np.random.normal(150, 80))
        clicks = max(0, int(np.random.normal(views * 0.05, 2)))
        actions = max(0, int(clicks * np.random.uniform(0.1, 0.3)))

        rows.append({
            "AD_ID": ad_id,
            "CPM": cpm,
            "VIEWS": max(1, views),
            "CLICKS": clicks,
            "ACTIONS": actions,
            "CHANNEL_NAME": channel,
            "DATE": date.strftime("%Y-%m-%d")
        })

    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(DATA_DIR, output_filename), index=False)
    logger.info(f"TRAIN dataset saved to {output_filename}")
    return df


# ============================================================
# TEST DATASET (упрощённый → приводим к формату TRAIN)
# ============================================================

def generate_test_dataset(
    n_rows=1500,
    output_filename="test_data.csv",
    seed=123
):
    random.seed(seed)
    np.random.seed(seed)
    os.makedirs(DATA_DIR, exist_ok=True)

    channels = [
        "topcareerschool", "hrsecrets_life", "Dirclub", "equium_russia",
        "potok_ads", "damirkhalilov", "smmrus", "Oskar_Hartmann",
        "optimalexperience", "inohodez", "antonovtg1", "profit_maker",
        "reforma_business", "mspiridonov", "yumaks"
    ]

    start = datetime(2023, 1, 1)
    end = datetime(2024, 12, 31)

    rows = []
    for i in range(1, n_rows + 1):
        cpm = np.round(np.random.uniform(3.0, 30.0), 2)
        channel = random.choice(channels)
        date = random_date(start, end)

        views = int(np.random.normal(200, 120))

        rows.append({
            "AD_ID": i,
            "CPM": cpm,
            "VIEWS": max(1, views),
            "CLICKS": 0,       # нет данных → ставим 0
            "ACTIONS": 0,      # нет данных → ставим 0
            "CHANNEL_NAME": channel,
            "DATE": date.strftime("%Y-%m-%d")
        })

    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(DATA_DIR, output_filename), index=False)
    logger.info(f"TEST dataset saved to {output_filename}")
    return df

def inject_cpm_anomalies(df, fraction=0.05, seed=42):
    np.random.seed(seed)
    df = df.copy()
    k = int(len(df) * fraction)
    if k == 0:
        return df

    idx = np.random.choice(df.index, size=k, replace=False)
    chunk = k // 3

    df.loc[idx[:chunk], "CPM"] = np.random.uniform(0.01, 1.0, size=chunk)
    df.loc[idx[chunk:2*chunk], "CPM"] = np.random.uniform(5000, 50000, size=chunk)
    df.loc[idx[2*chunk:], "CPM"] = -np.abs(np.random.uniform(1, 1000, size=k - 2*chunk))

    return df


def inject_views_anomalies(df, fraction=0.05, seed=42):
    np.random.seed(seed)
    df = df.copy()
    k = int(len(df) * fraction)
    if k == 0:
        return df

    idx = np.random.choice(df.index, size=k, replace=False)
    chunk = k // 3

    df.loc[idx[:chunk], "VIEWS"] = 0
    df.loc[idx[chunk:2*chunk], "VIEWS"] = df["VIEWS"].max() * 50
    df.loc[idx[2*chunk:], "VIEWS"] = int(-abs(df["VIEWS"].median()))

    return df
