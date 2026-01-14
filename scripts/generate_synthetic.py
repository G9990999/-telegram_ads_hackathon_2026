# scripts/generate_synthetic.py
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

def random_date(start_date, end_date):
    """
    Случайная дата между start_date и end_date.
    """
    delta = end_date - start_date
    random_days = random.randrange(delta.days + 1)
    return start_date + timedelta(days=random_days)

def generate_synthetic_data(
    n_rows: int = 1000,
    output_path: str = os.path.join(DATA_DIR, "synthetic_data.csv")
):
    channels = [
        "vc_ru", "meduzaio", "overhear", "rian_ru", "finanzru",
        "fun_channel", "it_geeks", "crypto_news", "sport_hub", "lifestyle_daily"
    ]

    start = datetime(2024, 1, 1)
    end = datetime(2025, 12, 31)

    rows = []
    for i in range(n_rows):
        cpm = np.round(np.random.uniform(50, 800), 2)  # CPM от 50 до 800
        channel = random.choice(channels)
        date = random_date(start, end)

        # Псевдомодель генерации VIEWS (для экспериментов)
        base = 1000 + cpm * np.random.uniform(5, 20)
        # Условная поправка по каналу
        channel_factor = {
            "vc_ru": 1.5,
            "meduzaio": 1.4,
            "overhear": 1.2,
            "rian_ru": 1.3,
            "finanzru": 1.1
        }.get(channel, 1.0)

        # сезонность: выходные меньше/больше
        dow = date.weekday()  # 0=Пн
        if dow >= 5:
            season_factor = 1.1  # выходные немного выше
        else:
            season_factor = 1.0

        views = base * channel_factor * season_factor
        # шум
        views = max(100, np.random.normal(views, views * 0.3))

        rows.append({
            "CPM": cpm,
            "CHANNEL_NAME": channel,
            "DATE": date.strftime("%Y-%m-%d"),
            "VIEWS": int(views)
        })

    df = pd.DataFrame(rows)
    df.to_csv(output_path, index=False)
    print(f"Synthetic dataset saved to {output_path}")


if __name__ == "__main__":
    generate_synthetic_data()
