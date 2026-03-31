import pandas as pd


def main() -> None:
    raw = pd.DataFrame(
        {
            "date": ["2025-01-02", "2025-01-03", "2025-01-06"],
            "close": [10.0, 10.2, 10.5],
        }
    )
    raw["date"] = pd.to_datetime(raw["date"])
    raw = raw.set_index("date").sort_index()

    print("=== 原始时间序列 ===")
    print(raw)
    print()

    print("=== 1) 建立完整日历并reindex（补齐缺失日期）===")
    full_calendar = pd.date_range("2025-01-02", "2025-01-07", freq="D")
    aligned = raw.reindex(full_calendar)
    aligned.index.name = "date"
    print(aligned)
    print()

    print("=== 2) 缺失值填充（前向填充）===")
    aligned["close_ffill"] = aligned["close"].ffill()
    print(aligned)
    print()

    print("=== 3) 日期切片与重采样 ===")
    print("切片 2025-01-03 到 2025-01-06:")
    print(aligned.loc["2025-01-03":"2025-01-06", ["close_ffill"]])
    print()
    print("按周重采样（周末最后值）:")
    print(aligned["close_ffill"].resample("W").last().to_frame("weekly_close"))


if __name__ == "__main__":
    main()
