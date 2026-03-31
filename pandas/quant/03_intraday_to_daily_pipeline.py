import pandas as pd


def load_minute_data() -> pd.DataFrame:
    """
    模拟分钟线数据（两只股票、两个交易日）。
    含一个异常成交量用于演示过滤。
    """
    df = pd.DataFrame(
        {
            "datetime": [
                "2025-01-02 09:30:00",
                "2025-01-02 09:31:00",
                "2025-01-02 09:32:00",
                "2025-01-03 09:30:00",
                "2025-01-03 09:31:00",
                "2025-01-03 09:32:00",
                "2025-01-02 09:30:00",
                "2025-01-02 09:31:00",
                "2025-01-02 09:32:00",
                "2025-01-03 09:30:00",
                "2025-01-03 09:31:00",
                "2025-01-03 09:32:00",
            ],
            "symbol": [
                "AAA",
                "AAA",
                "AAA",
                "AAA",
                "AAA",
                "AAA",
                "BBB",
                "BBB",
                "BBB",
                "BBB",
                "BBB",
                "BBB",
            ],
            "price": [10.0, 10.1, 10.2, 10.3, 10.4, 10.5, 20.0, 20.2, 20.1, 20.3, 20.4, 20.6],
            "volume": [100, 120, 110, 130, 150, 140, 200, 210, 999999, 220, 230, 240],
        }
    )
    return df


def clean_minute_data(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    cleaned["datetime"] = pd.to_datetime(cleaned["datetime"])
    cleaned["date"] = cleaned["datetime"].dt.normalize()
    cleaned = cleaned.sort_values(["symbol", "datetime"]).reset_index(drop=True)

    # 简单异常值过滤：剔除极端成交量（示例阈值）
    cleaned = cleaned[cleaned["volume"] <= 10000].copy()
    return cleaned


def calc_minute_features(df: pd.DataFrame) -> pd.DataFrame:
    featured = df.copy()

    # 分钟收益
    featured["ret_1m"] = featured.groupby("symbol")["price"].pct_change()

    # 每分钟成交额
    featured["turnover"] = featured["price"] * featured["volume"]
    return featured


def aggregate_to_daily(df: pd.DataFrame) -> pd.DataFrame:
    grouped = df.groupby(["symbol", "date"], as_index=False)

    daily = grouped.agg(
        open_price=("price", "first"),
        high_price=("price", "max"),
        low_price=("price", "min"),
        close_price=("price", "last"),
        volume=("volume", "sum"),
        turnover=("turnover", "sum"),
    )

    # VWAP = 成交额 / 成交量
    daily["vwap"] = daily["turnover"] / daily["volume"]

    # 日收益率（按股票分组）
    daily = daily.sort_values(["symbol", "date"]).reset_index(drop=True)
    daily["ret_1d"] = daily.groupby("symbol")["close_price"].pct_change()
    return daily


def export_outputs(minute_df: pd.DataFrame, daily_df: pd.DataFrame) -> None:
    minute_path = "pandas/outputs/minute_features.csv"
    daily_path = "pandas/outputs/daily_bars.csv"
    minute_df.to_csv(minute_path, index=False)
    daily_df.to_csv(daily_path, index=False)
    print(f"[导出] {minute_path}")
    print(f"[导出] {daily_path}")


def main() -> None:
    print("=== Step 1: 读取分钟线 ===")
    minute_raw = load_minute_data()
    print(minute_raw)
    print()

    print("=== Step 2: 清洗分钟线（含异常值过滤）===")
    minute_clean = clean_minute_data(minute_raw)
    print(minute_clean)
    print()

    print("=== Step 3: 分钟特征计算 ===")
    minute_feat = calc_minute_features(minute_clean)
    print(minute_feat)
    print()

    print("=== Step 4: 聚合到日线 + VWAP ===")
    daily_df = aggregate_to_daily(minute_feat)
    print(daily_df)
    print()

    print("=== Step 5: 导出结果 ===")
    export_outputs(minute_feat, daily_df)


if __name__ == "__main__":
    main()
