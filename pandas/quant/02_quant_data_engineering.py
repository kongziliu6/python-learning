import pandas as pd


def load_raw_data() -> pd.DataFrame:
    """
    模拟读取原始行情数据。
    实际项目中可替换为 pd.read_csv / 数据库读取。
    """
    raw = pd.DataFrame(
        {
            "date": [
                "2025-01-01",
                "2025-01-02",
                "2025-01-03",
                "2025-01-03",  # 故意放重复行，演示去重
                "2025-01-01",
                "2025-01-02",
                "2025-01-03",
            ],
            "symbol": ["AAA", "AAA", "AAA", "AAA", "BBB", "BBB", "BBB"],
            "close": [10.0, 10.3, None, None, 20.0, 20.4, 20.8],
            "volume": [1000, 1200, 1100, 1100, 2000, None, 2100],
        }
    )
    return raw


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    # 标准化时间类型并排序
    cleaned = df.copy()
    cleaned["date"] = pd.to_datetime(cleaned["date"])
    cleaned = cleaned.sort_values(["symbol", "date"]).reset_index(drop=True)

    # 去除同一 symbol/date 的重复记录（保留最后一条）
    cleaned = cleaned.drop_duplicates(subset=["symbol", "date"], keep="last")

    # 缺失值处理：价格前向填充，成交量空值补 0
    cleaned["close"] = cleaned.groupby("symbol")["close"].ffill()
    cleaned["volume"] = cleaned["volume"].fillna(0)

    return cleaned


def validate_data(df: pd.DataFrame) -> None:
    """
    基础数据质量校验：
    1) 关键字段非空
    2) 无重复键
    3) 价格非负
    """
    required_cols = ["date", "symbol", "close", "volume"]
    null_counts = df[required_cols].isna().sum()
    if null_counts.any():
        raise ValueError(f"关键字段存在缺失值: {null_counts.to_dict()}")

    duplicate_count = df.duplicated(subset=["symbol", "date"]).sum()
    if duplicate_count > 0:
        raise ValueError(f"存在重复 symbol/date 记录: {duplicate_count}")

    if (df["close"] < 0).any():
        raise ValueError("存在负价格数据，需排查数据源")


def build_factors(df: pd.DataFrame) -> pd.DataFrame:
    factor_df = df.copy()
    factor_df = factor_df.sort_values(["symbol", "date"]).reset_index(drop=True)

    # 收益率、短期动量、未来收益标签
    factor_df["ret_1d"] = factor_df.groupby("symbol")["close"].pct_change()
    factor_df["mom_2d"] = factor_df.groupby("symbol")["close"].pct_change(periods=2)
    factor_df["fwd_ret_1d"] = factor_df.groupby("symbol")["ret_1d"].shift(-1)

    # 截面排名（同交易日内）
    factor_df["mom_rank"] = factor_df.groupby("date")["mom_2d"].rank(ascending=False, method="dense")

    return factor_df


def export_data(df: pd.DataFrame) -> None:
    """
    导出为 Parquet（量化数据开发常用）。
    未安装 parquet 引擎时，回退导出 csv。
    """
    parquet_path = "pandas/outputs/factor_data.parquet"
    csv_path = "pandas/outputs/factor_data_fallback.csv"

    try:
        df.to_parquet(parquet_path, index=False)
        print(f"[导出成功] {parquet_path}")
    except Exception as e:
        print(f"[提示] Parquet 导出失败（可能缺少 pyarrow/fastparquet）：{e}")
        df.to_csv(csv_path, index=False)
        print(f"[已回退导出 CSV] {csv_path}")


def main() -> None:
    print("=== Step 1: 读取原始数据 ===")
    raw_df = load_raw_data()
    print(raw_df)
    print()

    print("=== Step 2: 数据清洗 ===")
    clean_df = clean_data(raw_df)
    print(clean_df)
    print()

    print("=== Step 3: 数据校验 ===")
    validate_data(clean_df)
    print("数据校验通过")
    print()

    print("=== Step 4: 构建因子与标签 ===")
    factor_df = build_factors(clean_df)
    print(factor_df)
    print()

    print("=== Step 5: 导出结果 ===")
    export_data(factor_df)


if __name__ == "__main__":
    main()
