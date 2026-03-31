import pandas as pd


def main() -> None:
    # 行情时间点（左表）
    left = pd.DataFrame(
        {
            "symbol": ["AAA", "AAA", "AAA", "BBB", "BBB"],
            "trade_time": [
                "2025-01-02 10:00:00",
                "2025-01-02 11:00:00",
                "2025-01-02 14:00:00",
                "2025-01-02 10:30:00",
                "2025-01-02 13:30:00",
            ],
            "close": [10.0, 10.1, 10.3, 20.0, 20.2],
        }
    )

    # 事件公告时间（右表）
    right = pd.DataFrame(
        {
            "symbol": ["AAA", "AAA", "BBB"],
            "announce_time": ["2025-01-02 09:45:00", "2025-01-02 12:00:00", "2025-01-02 10:00:00"],
            "signal": [1, -1, 1],
        }
    )

    left["trade_time"] = pd.to_datetime(left["trade_time"])
    right["announce_time"] = pd.to_datetime(right["announce_time"])

    left = left.sort_values(["symbol", "trade_time"]).reset_index(drop=True)
    right = right.sort_values(["symbol", "announce_time"]).reset_index(drop=True)

    print("=== 左表：行情时间点 ===")
    print(left)
    print()
    print("=== 右表：公告时间点 ===")
    print(right)
    print()

    print("=== merge_asof: 每个交易时点匹配最近过去公告 ===")
    out_parts = []
    for symbol in left["symbol"].unique():
        l = left[left["symbol"] == symbol]
        r = right[right["symbol"] == symbol]
        out = pd.merge_asof(
            l,
            r,
            left_on="trade_time",
            right_on="announce_time",
            by="symbol",
            direction="backward",
        )
        out_parts.append(out)

    aligned = pd.concat(out_parts, ignore_index=True)
    print(aligned)
    print()

    print("=== 对比：普通等值 merge（通常匹配不到）===")
    wrong = pd.merge(
        left,
        right,
        left_on=["symbol", "trade_time"],
        right_on=["symbol", "announce_time"],
        how="left",
    )
    print(wrong)


if __name__ == "__main__":
    main()
