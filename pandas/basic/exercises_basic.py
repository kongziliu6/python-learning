import pandas as pd


def exercise_1() -> None:
    print("\n[基础练习1] 分组收益率与滞后值")
    df = pd.DataFrame(
        {
            "date": ["2025-01-02", "2025-01-03", "2025-01-02", "2025-01-03"],
            "symbol": ["AAA", "AAA", "BBB", "BBB"],
            "close": [10.0, 10.2, 20.0, 20.5],
        }
    )
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values(["symbol", "date"])

    # TODO: 补全 prev_close 和 ret_1d
    df["prev_close"] = df.groupby("symbol")["close"].shift(1)
    df["ret_1d"] = df.groupby("symbol")["close"].pct_change()
    print(df)


def exercise_2() -> None:
    print("\n[基础练习2] 补齐日期与前向填充")
    df = pd.DataFrame(
        {
            "date": ["2025-01-02", "2025-01-04", "2025-01-06"],
            "close": [10.0, 10.3, 10.5],
        }
    )
    df["date"] = pd.to_datetime(df["date"])
    df = df.set_index("date")

    # TODO: 用 reindex 补齐 2025-01-02 到 2025-01-06 每日日期，并前向填充 close
    idx = pd.date_range("2025-01-02", "2025-01-06", freq="D")
    out = df.reindex(idx)
    out["close"] = out["close"].ffill()
    print(out)


def exercise_3() -> None:
    print("\n[基础练习3] merge_asof 时间对齐")
    left = pd.DataFrame(
        {
            "symbol": ["AAA", "AAA"],
            "trade_time": ["2025-01-02 10:00:00", "2025-01-02 14:00:00"],
        }
    )
    right = pd.DataFrame(
        {
            "symbol": ["AAA", "AAA"],
            "announce_time": ["2025-01-02 09:30:00", "2025-01-02 12:00:00"],
            "signal": [1, -1],
        }
    )
    left["trade_time"] = pd.to_datetime(left["trade_time"])
    right["announce_time"] = pd.to_datetime(right["announce_time"])

    # TODO: 用 merge_asof 对齐最近过去公告
    out = pd.merge_asof(
        left.sort_values("trade_time"),
        right.sort_values("announce_time"),
        left_on="trade_time",
        right_on="announce_time",
        by="symbol",
        direction="backward",
    )
    print(out)


if __name__ == "__main__":
    exercise_1()
    exercise_2()
    exercise_3()
