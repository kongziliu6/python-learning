import pandas as pd


def main() -> None:
    # 构造模拟日频行情数据
    dates = pd.date_range("2025-01-01", periods=10, freq="D")
    price = pd.Series([10, 10.2, 10.1, 10.5, 10.8, 10.7, 11.0, 10.9, 11.3, 11.5], index=dates)

    df = pd.DataFrame({"close": price})
    print("=== 原始日频收盘价 ===")
    print(df)
    print()

    print("=== 1) 计算日收益率 ===")
    df["ret_1d"] = df["close"].pct_change()
    print(df)
    print()

    print("=== 2) 计算 3 日滚动均值与波动率 ===")
    df["ma_3"] = df["close"].rolling(window=3).mean()
    df["vol_3"] = df["ret_1d"].rolling(window=3).std()
    print(df)
    print()

    print("=== 3) 重采样为周频（最后一个交易日价格）===")
    weekly = df["close"].resample("W").last().to_frame(name="close_weekly")
    print(weekly)


if __name__ == "__main__":
    main()
