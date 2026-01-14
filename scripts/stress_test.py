# scripts/stress_test.py
import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

from utils.generator import (
    generate_train_dataset,
    generate_test_dataset,
    inject_cpm_anomalies,
    inject_views_anomalies
)

from utils.util import add_time_features
from utils.logger import logger
from config import MODEL_DIR, DATA_DIR, RANDOM_STATE, TEST_SIZE

from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestRegressor


def train_model(df, channels_df):
    """Обучает модель на переданном датасете и возвращает MAE, RMSE."""
    df = add_time_features(df)
    df = df.merge(channels_df, on="CHANNEL_NAME", how="left")

    target = "VIEWS"

    numeric_features = [
        "CPM", "day_of_week", "month", "is_weekend",
        "SUBSCRIBERS", "ER", "AVG_POST_REACH",
        "GROWTH_30D", "CPL", "ADS_COUNT", "POSTING_FREQUENCY"
    ]

    categorical_features = ["CHANNEL_NAME", "CATEGORY"]

    used_cols = numeric_features + categorical_features + [target]
    df = df[used_cols].dropna()

    X = df.drop(columns=[target])
    y = df[target]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE
    )

    numeric_transformer = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median"))
    ])

    categorical_transformer = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore"))
    ])

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, numeric_features),
            ("cat", categorical_transformer, categorical_features),
        ]
    )

    model = RandomForestRegressor(
        random_state=RANDOM_STATE,
        n_jobs=-1,
        n_estimators=200
    )

    pipe = Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("model", model)
    ])

    pipe.fit(X_train, y_train)
    y_pred = pipe.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred)
    rmse = root_mean_squared_error(y_test, y_pred, squared=False)

    return mae, rmse


def main():
    logger.info("=== STRESS TEST STARTED ===")

    # 1. Генерация нормальных данных
    df = generate_train_dataset(
        n_rows=3000,
        output_filename="synthetic_normal.csv"
    )

    channels_df = generate_synthetic_channels_metrics()

    # 2. Генерация аномальных данных
    df_anom = df_normal.copy()
    df_anom = inject_cpm_anomalies(df_anom, fraction=0.1)
    df_anom = inject_views_anomalies(df_anom, fraction=0.1)

    # 3. Обучение baseline модели
    logger.info("Training baseline model...")
    mae_normal, rmse_normal = train_model(df_normal, channels_df)

    # 4. Обучение модели на аномальных данных
    logger.info("Training anomaly model...")
    mae_anom, rmse_anom = train_model(df_anom, channels_df)

    # 5. Формирование отчёта
    report = f"""
===========================
   STRESS TEST REPORT
===========================

Baseline model (normal data):
    MAE  = {mae_normal:.2f}
    RMSE = {rmse_normal:.2f}

Model trained on anomalous data:
    MAE  = {mae_anom:.2f}
    RMSE = {rmse_anom:.2f}

Δ Difference (Anomalies - Normal):
    MAE  = {mae_anom - mae_normal:.2f}
    RMSE = {rmse_anom - rmse_normal:.2f}

Interpretation:
- Если MAE/RMSE сильно выросли → модель чувствительна к аномалиям.
- Если метрики почти не изменились → модель устойчива.
"""

    print(report)

    # 6. Сохранение отчёта
    report_path = os.path.join("logs", "stress_test_report.txt")
    with open(report_path, "w") as f:
        f.write(report)

    logger.info(f"Stress test report saved to {report_path}")
    logger.info("=== STRESS TEST FINISHED ===")


if __name__ == "__main__":
    main()
