# scripts/collect_tgstat.py
import requests
import time
import pandas as pd
from typing import List, Dict, Optional

TGSTAT_API_KEY = "5ae7c6bb062c9fe0bd522277f135e2ce"  # подставь свой токен

def get_channel_stats(channel_username: str) -> Optional[Dict]:
    url = "https://api.tgstat.ru/channels/stat"
    params = {
        "token": TGSTAT_API_KEY,
        "channelId": channel_username
    }

    response = requests.get(url, params=params)
    data = response.json()

    if data.get("ok"):
        stats = data["result"]
        return {
            "CHANNEL_NAME": channel_username,
            "SUBSCRIBERS": stats.get("participants_count"),
            "ER": stats.get("er"),
            "AVG_POST_REACH": stats.get("avg_post_reach"),
            "AVG_POST_REACH_24H": stats.get("avg_post_reach_24h"),
            "AVG_POST_REACH_48H": stats.get("avg_post_reach_48h"),
            "AVG_POST_REACH_72H": stats.get("avg_post_reach_72h"),
            "CATEGORY": stats.get("category"),
            "GROWTH_30D": stats.get("growth_30d"),
            "CPL": stats.get("cpl"),
            "ADS_COUNT": stats.get("ads_count"),
            "POSTING_FREQUENCY": stats.get("posting_frequency")
        }
    else:
        print(f"Error for channel {channel_username}: {data}")
        return None
