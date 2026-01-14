# pipelines/pipeline.py
import pandas as pd
from sklearn.model_selection import train_test_split

from utils.util import add_time_features


df = pd.read_csv("data/AllData.csv")

df = df.dropna(subset=["VIEWS"])
df = df[(df["CPM"] > 0) & (df["VIEWS"] > 0)]

df["DATE"] = pd.to_datetime(df["DATE"], errors="coerce")
df = df.dropna(subset=["DATE"])

features = ["CPM", "CHANNEL_NAME", "DATE"]
target = "VIEWS"

df_model = df[features + [target]].copy()

X_train, X_test, y_train, y_test = train_test_split(
    df_model[features],
    df_model[target],
    test_size=0.2,
    random_state=42
)

X_train = add_time_features(X_train)
X_test = add_time_features(X_test)

# Если нужно обогащение:
"""
import os
channels_df = pd.read_csv(os.path.join("data", "channels_features.csv"))
X_train = X_train.merge(channels_df, on="CHANNEL_NAME", how="left")
X_test = X_test.merge(channels_df, on="CHANNEL_NAME", how="left")
"""
