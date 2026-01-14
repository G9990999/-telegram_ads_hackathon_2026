# tests/test_generator_smoke.py
import os
from utils.generator import generate_train_dataset, generate_test_dataset
from config import DATA_DIR


def test_train_dataset_generated():
    df = generate_train_dataset(output_filename="train_test.csv")
    assert len(df) > 0
    assert os.path.exists(os.path.join(DATA_DIR, "train_test.csv"))


def test_test_dataset_generated():
    df = generate_test_dataset(output_filename="test_test.csv")
    assert len(df) > 0
    assert os.path.exists(os.path.join(DATA_DIR, "test_test.csv"))
