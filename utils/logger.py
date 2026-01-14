import logging
import os
from config import LOG_DIR

LOG_FILE = os.path.join(LOG_DIR, "app.log")

logging.basicConfig(
    level="INFO",
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("tg_ads_hack")
