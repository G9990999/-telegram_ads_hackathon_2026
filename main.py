

def collect_from_alldata(all_data_path: str, output_path: str, max_channels: int = 100):
    df = pd.read_csv(all_data_path)
    channels = df["CHANNEL_NAME"].dropna().unique().tolist()
    channels = channels[:max_channels]  # ограничение для теста

    stats_list = []

    for i, ch in enumerate(channels, start=1):
        print(f"[{i}/{len(channels)}] Fetching {ch}...")
        stats = get_channel_stats(ch)
        if stats:
            stats_list.append(stats)
        time.sleep(0.5)  # пауза, чтобы не долбить API

    if stats_list:
        df_stats = pd.DataFrame(stats_list)
        df_stats.to_csv(output_path, index=False)
        print(f"Saved {len(df_stats)} channels to {output_path}")
    else:
        print("No data collected.")

if __name__ == "__main__":
    collect_from_alldata(
        all_data_path="data/AllData.csv",
        output_path="data/channels_features.csv",
        max_channels=100
    )
