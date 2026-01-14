# scripts/train_model.py
import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split, GridSearchCV, KFold
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

import mlflow
import mlflow.sklearn

from config import (
    DATA_DIR,
    MODEL_DIR,
    ALL_DATA_FILE,
    CHANNELS_FILE,
    RANDOM_STATE,
    TEST_SIZE,
)
from utils.generator import generate_synthetic_dataset
from utils.validation import validate_dataframe
from utils.util import add_time_features, load_main_and_channels
from utils.logger import logger


def train():
    logger.info("=== Training started ===")

    # 1. Загрузка данных (если нет AllData — генерируем synthetic)
    all_data_path = os.path.join(DATA_DIR, ALL_DATA_FILE)
    channels_path = os.path.join(DATA_DIR, CHANNELS_FILE)

    if not os.path.exists(all_data_path):
        logger.warning(f"{ALL_DATA_FILE} not found — generating synthetic dataset")
        generate_synthetic_dataset(output_filename=ALL_DATA_FILE)

    if not os.path.exists(channels_path):
        logger.warning(f"{CHANNELS_FILE} not found — generating synthetic channel metrics")
        from utils.generator import generate_synthetic_channels_metrics
        generate_synthetic_channels_metrics(output_filename=CHANNELS_FILE)

    df, channels_df = load_main_and_channels(
        all_data_filename=ALL_DATA_FILE,
        channels_filename=CHANNELS_FILE,
    )

    if not validate_dataframe(df, "AllData"):
        raise ValueError("Dataset validation failed")

    # 2. Базовая очистка
    df = df.dropna(subset=["VIEWS", "CPM", "CHANNEL_NAME", "DATE"])
    df = df[(df["CPM"] > 0) & (df["VIEWS"] > 0)]

    # 3. Обогащение и временные фичи
    df = add_time_features(df, date_col="DATE")
    df = df.merge(channels_df, on="CHANNEL_NAME", how="left")

    # 4. Признаки и целевая
    target = "VIEWS"

    numeric_features = [
        "CPM",
        "day_of_week",
        "month",
        "is_weekend",
        "SUBSCRIBERS",
        "ER",
        "AVG_POST_REACH",
        "GROWTH_30D",
        "CPL",
        "ADS_COUNT",
        "POSTING_FREQUENCY",
    ]

    categorical_features = [
        "CHANNEL_NAME",
        "CATEGORY",
    ]

    used_cols = numeric_features + categorical_features + [target]
    df_model = df[used_cols].dropna().copy()

    X = df_model.drop(columns=[target])
    y = df_model[target]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE
    )

    # 5. Препроцессинг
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

    # 6. Модель
    rf = RandomForestRegressor(random_state=RANDOM_STATE, n_jobs=-1)

    pipe = Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("model", rf)
    ])

    param_grid = {
        "model__n_estimators": [200],
        "model__max_depth": [None, 20],
        "model__min_samples_split": [2, 5],
        "model__min_samples_leaf": [1, 2],
    }

    cv = KFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)

    # 7. MLflow эксперимент
    mlflow.set_experiment("telegram_reach_prediction")

    with mlflow.start_run():
        logger.info("Started MLflow run")

        grid = GridSearchCV(
            estimator=pipe,
            param_grid=param_grid,
            scoring="neg_mean_absolute_error",
            cv=cv,
            n_jobs=-1,
            verbose=2,
        )

        grid.fit(X_train, y_train)
        best_model = grid.best_estimator_

        y_pred = best_model.predict(X_test)
        mae = mean_absolute_error(y_test, y_pred)
        rmse = mean_squared_error(y_test, y_pred, squared=False)

        logger.info(f"Best params: {grid.best_params_}")
        logger.info(f"MAE: {mae:.4f}, RMSE: {rmse:.4f}")

        # Логируем параметры и метрики
        for param_name, param_value in grid.best_params_.items():
            mlflow.log_param(param_name, param_value)

        mlflow.log_metric("MAE", mae)
        mlflow.log_metric("RMSE", rmse)

        # Логируем модель в MLflow
        mlflow.sklearn.log_model(best_model, "model")

        # Сохраняем модель в файловую систему
        model_path = os.path.join(MODEL_DIR, "model.joblib")
        os.makedirs(MODEL_DIR, exist_ok=True)
        joblib.dump(best_model, model_path)
        logger.info(f"Model saved to {model_path}")

        logger.info("MLflow run completed")

    logger.info("=== Training finished ===")


if __name__ == "__main__":
    train()
