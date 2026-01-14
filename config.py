import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data")
MODEL_DIR = os.path.join(BASE_DIR, "models")
LOG_DIR = os.path.join(BASE_DIR, "logs")

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

# TgStat API
TGSTAT_API_KEY = os.getenv("TGSTAT_API_KEY", "5ae7c6bb062c9fe0bd522277f135e2ce")
ALL_DATA_FILE = "AllData.csv"
CHANNELS_FILE = "channels_features.csv"

RANDOM_STATE = 42
TEST_SIZE = 0.2
