import pandas as pd


def load_price_data() -> pd.DataFrame:
    # 日频行情（收盘后可得）
    return pd.DataFrame(
        {
            "symbol": ["AAA", "AAA", "AAA", "BBB", "BBB", "BBB"],
            "trade_date": [
                "2025-01-02",
                "2025-01-03",
                "2025-01-06",
                "2025-01-02",
                "2025-01-03",
                "2025-01-06",
            ],
            "close": [10.0, 10.2, 10.5, 20.0, 20.3, 20.6],
            "volume": [1000, 1100, 1200, 2000, 2100, 2200],
        }
    )


def load_factor_data() -> pd.DataFrame:
    # 假设这是模型侧生成的日频因子
    return pd.DataFrame(
        {
            "symbol": ["AAA", "AAA", "AAA", "BBB", "BBB", "BBB"],
            "trade_date": [
                "2025-01-02",
                "2025-01-03",
                "2025-01-06",
                "2025-01-02",
                "2025-01-03",
                "2025-01-06",
            ],
            "momentum_2d": [0.01, 0.02, 0.03, 0.005, 0.015, 0.025],
            "volatility_3d": [0.012, 0.013, 0.015, 0.02, 0.018, 0.017],
        }
    )


def load_financial_report_data() -> pd.DataFrame:
    """
    财务数据按公告时间生效：
    在量化数据中需要用生效时间对齐，不能直接按交易日等值 merge。
    """
    return pd.DataFrame(
        {
            "symbol": ["AAA", "AAA", "BBB", "BBB"],
            "announce_time": [
                "2025-01-01 18:00:00",
                "2025-01-05 18:00:00",
                "2025-01-01 18:00:00",
                "2025-01-04 18:00:00",
            ],
            "pe_ttm": [18.0, 17.5, 25.0, 24.0],
            "roe_ttm": [0.12, 0.125, 0.09, 0.095],
        }
    )


def preprocess(price: pd.DataFrame, factor: pd.DataFrame, financial: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    p = price.copy()
    f = factor.copy()
    fin = financial.copy()

    p["trade_date"] = pd.to_datetime(p["trade_date"])
    p["trade_time"] = p["trade_date"] + pd.Timedelta(hours=15)

    f["trade_date"] = pd.to_datetime(f["trade_date"])

    fin["announce_time"] = pd.to_datetime(fin["announce_time"])

    p = p.sort_values(["symbol", "trade_time"]).reset_index(drop=True)
    f = f.sort_values(["symbol", "trade_date"]).reset_index(drop=True)
    fin = fin.sort_values(["symbol", "announce_time"]).reset_index(drop=True)
    return p, f, fin


def align_multisource_data(price: pd.DataFrame, factor: pd.DataFrame, financial: pd.DataFrame) -> pd.DataFrame:
    # 行情 + 因子：同频同日，可直接等值 merge
    merged = pd.merge(price, factor, on=["symbol", "trade_date"], how="left")

    # 行情 + 财务：用 merge_asof 取“当前时点之前最近一次公告”
    aligned_parts = []
    for symbol in merged["symbol"].unique():
        left_symbol = merged[merged["symbol"] == symbol].sort_values("trade_time")
        right_symbol = financial[financial["symbol"] == symbol].sort_values("announce_time")

        aligned_symbol = pd.merge_asof(
            left_symbol,
            right_symbol,
            left_on="trade_time",
            right_on="announce_time",
            by="symbol",
            direction="backward",
        )
        aligned_parts.append(aligned_symbol)

    aligned = pd.concat(aligned_parts, ignore_index=True)
    aligned = aligned.sort_values(["symbol", "trade_date"]).reset_index(drop=True)

    # 未来收益标签（回测/训练目标）
    aligned["ret_1d"] = aligned.groupby("symbol")["close"].pct_change()
    aligned["fwd_ret_1d"] = aligned.groupby("symbol")["ret_1d"].shift(-1)
    return aligned


def export_result(df: pd.DataFrame) -> None:
    path = "pandas/outputs/multisource_aligned.csv"
    df.to_csv(path, index=False)
    print(f"[导出] {path}")


def main() -> None:
    print("=== Step 1: 读取多源数据 ===")
    price = load_price_data()
    factor = load_factor_data()
    financial = load_financial_report_data()
    print("price:")
    print(price)
    print("factor:")
    print(factor)
    print("financial:")
    print(financial)
    print()

    print("=== Step 2: 预处理时间字段 ===")
    price_p, factor_p, fin_p = preprocess(price, factor, financial)
    print(price_p[["symbol", "trade_date", "trade_time", "close"]])
    print()

    print("=== Step 3: 多源对齐（含 merge_asof）===")
    aligned = align_multisource_data(price_p, factor_p, fin_p)
    print(aligned)
    print()

    print("=== Step 4: 导出结果 ===")
    export_result(aligned)


if __name__ == "__main__":
    main()
