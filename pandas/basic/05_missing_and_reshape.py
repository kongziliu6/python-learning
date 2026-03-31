import pandas as pd


def main() -> None:
    df = pd.DataFrame(
        {
            "date": ["2025-01-01", "2025-01-02", "2025-01-03", "2025-01-04"],
            "symbol": ["AAA", "AAA", "AAA", "AAA"],
            "close": [10.0, None, 10.3, None],
            "volume": [1000, 1200, None, 1400],
        }
    )

    print("=== 原始数据（含缺失值）===")
    print(df)
    print()

    print("=== 1) 缺失值检查 ===")
    print(df.isna().sum())
    print()

    print("=== 2) 缺失值填充（前向填充）===")
    filled = df.copy()
    filled["close"] = filled["close"].ffill()
    filled["volume"] = filled["volume"].fillna(0)
    print(filled)
    print()

    print("=== 3) 长表转宽表（pivot）===")
    long_df = pd.DataFrame(
        {
            "date": ["2025-01-01", "2025-01-01", "2025-01-02", "2025-01-02"],
            "symbol": ["AAA", "BBB", "AAA", "BBB"],
            "close": [10.0, 20.0, 10.2, 20.5],
        }
    )
    wide_df = long_df.pivot(index="date", columns="symbol", values="close")
    print(wide_df)
    print()

    print("=== 4) 宽表转长表（melt）===")
    back_to_long = wide_df.reset_index().melt(id_vars="date", var_name="symbol", value_name="close")
    print(back_to_long)


if __name__ == "__main__":
    main()
