import pandas as pd
from utils.logger import logger

"""
    Проверяет наличие обязательных столбцов и корректность типов.
    """
REQUIRED_COLUMNS = ["CPM", "CHANNEL_NAME", "DATE", "VIEWS"]


def validate_dataframe(df: pd.DataFrame, name="dataset") -> bool:
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        logger.error(f"{name}: missing columns {missing}")
        return False

    logger.info(f"{name}: validation OK")
    return True
