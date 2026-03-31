import pandas as pd


def main() -> None:
    # 模拟两只股票的日频收盘价数据
    df = pd.DataFrame(
        {
            "date": [
                "2025-01-01",
                "2025-01-02",
                "2025-01-03",
                "2025-01-01",
                "2025-01-02",
                "2025-01-03",
            ],
            "symbol": ["AAA", "AAA", "AAA", "BBB", "BBB", "BBB"],
            "close": [10.0, 10.3, 10.1, 20.0, 20.4, 20.8],
        }
    )
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values(["symbol", "date"]).reset_index(drop=True)

    print("=== 原始数据 ===")
    print(df)
    print()

    # 按股票分组计算 1 日收益率
    df["ret_1d"] = df.groupby("symbol")["close"].pct_change()

    # 简单动量因子：近 2 日价格变化率
    df["mom_2d"] = df.groupby("symbol")["close"].pct_change(periods=2)

    # 未来 1 日收益（标签），用于回测或监督学习任务
    df["fwd_ret_1d"] = df.groupby("symbol")["ret_1d"].shift(-1)

    print("=== 因子与标签 ===")
    print(df)
    print()

    print("=== 截面排名（按同一交易日的 mom_2d）===")
    df["mom_rank"] = df.groupby("date")["mom_2d"].rank(ascending=False, method="dense")
    print(df[["date", "symbol", "mom_2d", "mom_rank", "fwd_ret_1d"]])


if __name__ == "__main__":
    main()
