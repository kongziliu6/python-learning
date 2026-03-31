import pandas as pd


def main() -> None:
    df = pd.DataFrame(
        {
            "date": [
                "2025-01-02",
                "2025-01-03",
                "2025-01-06",
                "2025-01-02",
                "2025-01-03",
                "2025-01-06",
            ],
            "symbol": ["AAA", "AAA", "AAA", "BBB", "BBB", "BBB"],
            "close": [10.0, 10.2, 10.5, 20.0, 20.1, 20.6],
            "volume": [1000, 1200, 1100, 2000, 2100, 2200],
        }
    )
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values(["symbol", "date"]).reset_index(drop=True)

    print("=== 原始数据 ===")
    print(df)
    print()

    print("=== 1) groupby + shift: 取前一日收盘价 ===")
    df["prev_close"] = df.groupby("symbol")["close"].shift(1)
    print(df[["date", "symbol", "close", "prev_close"]])
    print()

    print("=== 2) groupby + pct_change: 日收益率 ===")
    df["ret_1d"] = df.groupby("symbol")["close"].pct_change()
    print(df[["date", "symbol", "close", "ret_1d"]])
    print()

    print("=== 3) groupby + transform: 按股票做zscore ===")
    df["close_z"] = df.groupby("symbol")["close"].transform(
        lambda s: (s - s.mean()) / s.std(ddof=0)
    )
    print(df[["date", "symbol", "close", "close_z"]])
    print()

    print("=== 4) groupby + rolling: 2日滚动均值 ===")
    df["ma_2"] = (
        df.groupby("symbol")["close"]
        .rolling(window=2)
        .mean()
        .reset_index(level=0, drop=True)
    )
    print(df[["date", "symbol", "close", "ma_2"]])


if __name__ == "__main__":
    main()
