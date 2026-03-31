import pandas as pd


def load_factor_panel() -> pd.DataFrame:
    """
    模拟因子面板数据：
    - factor: 当日可用因子值
    - fwd_ret_1d: 下一交易日收益（标签）
    """
    return pd.DataFrame(
        {
            "date": [
                "2025-01-02",
                "2025-01-02",
                "2025-01-02",
                "2025-01-02",
                "2025-01-03",
                "2025-01-03",
                "2025-01-03",
                "2025-01-03",
                "2025-01-06",
                "2025-01-06",
                "2025-01-06",
                "2025-01-06",
            ],
            "symbol": ["AAA", "BBB", "CCC", "DDD"] * 3,
            "factor": [0.8, 0.2, -0.1, -0.5, 0.7, 0.1, -0.2, -0.6, 0.9, 0.3, -0.15, -0.4],
            "fwd_ret_1d": [0.015, 0.005, -0.002, -0.01, 0.012, 0.003, -0.004, -0.008, 0.02, 0.007, -0.001, -0.006],
        }
    )


def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["date"] = pd.to_datetime(out["date"])
    out = out.sort_values(["date", "symbol"]).reset_index(drop=True)
    return out


def calc_ic(df: pd.DataFrame) -> pd.DataFrame:
    """
    IC: 当日因子值与未来收益的截面相关性（Spearman）。
    """
    ic_series = df.groupby("date")[["factor", "fwd_ret_1d"]].apply(
        lambda x: x["factor"].corr(x["fwd_ret_1d"], method="spearman")
    )
    ic_df = ic_series.reset_index(name="ic")
    ic_df["ic_ma_3"] = ic_df["ic"].rolling(3, min_periods=1).mean()
    return ic_df


def calc_quantile_returns(df: pd.DataFrame, q: int = 3) -> pd.DataFrame:
    """
    按日期对因子分层，统计各层未来收益均值。
    q=3 代表低/中/高三组。
    """
    out = df.copy()
    out["group"] = out.groupby("date")["factor"].transform(
        lambda s: pd.qcut(s, q=q, labels=False, duplicates="drop") + 1
    )

    grouped = (
        out.groupby(["date", "group"], as_index=False)["fwd_ret_1d"]
        .mean()
        .rename(columns={"fwd_ret_1d": "group_ret"})
    )
    return grouped


def calc_top_bottom_spread(quantile_ret: pd.DataFrame) -> pd.DataFrame:
    """
    最高组 - 最低组 的收益差，常用于观察因子单调性。
    """
    pivot = quantile_ret.pivot(index="date", columns="group", values="group_ret")
    min_group = min(pivot.columns)
    max_group = max(pivot.columns)
    spread = pd.DataFrame(
        {
            "date": pivot.index,
            "spread_top_bottom": pivot[max_group] - pivot[min_group],
        }
    ).reset_index(drop=True)
    spread["cum_spread"] = (1 + spread["spread_top_bottom"]).cumprod() - 1
    return spread


def calc_turnover(df: pd.DataFrame, top_n: int = 2) -> pd.DataFrame:
    """
    简化换手率：
    每日选 top_n 因子股票，比较与上一日重合度。
    turnover = 1 - overlap_ratio
    """
    top_by_day = (
        df.sort_values(["date", "factor"], ascending=[True, False])
        .groupby("date")
        .head(top_n)
        .groupby("date")["symbol"]
        .apply(set)
    )

    dates = top_by_day.index.to_list()
    records = []
    for i, d in enumerate(dates):
        if i == 0:
            records.append({"date": d, "turnover": None})
            continue
        prev_set = top_by_day.iloc[i - 1]
        curr_set = top_by_day.iloc[i]
        overlap_ratio = len(prev_set & curr_set) / top_n
        records.append({"date": d, "turnover": 1 - overlap_ratio})

    return pd.DataFrame(records)


def export_results(ic_df: pd.DataFrame, quantile_ret: pd.DataFrame, spread: pd.DataFrame, turnover: pd.DataFrame) -> None:
    ic_df.to_csv("pandas/outputs/factor_ic.csv", index=False)
    quantile_ret.to_csv("pandas/outputs/factor_quantile_returns.csv", index=False)
    spread.to_csv("pandas/outputs/factor_spread.csv", index=False)
    turnover.to_csv("pandas/outputs/factor_turnover.csv", index=False)
    print("[导出] pandas/outputs/factor_ic.csv")
    print("[导出] pandas/outputs/factor_quantile_returns.csv")
    print("[导出] pandas/outputs/factor_spread.csv")
    print("[导出] pandas/outputs/factor_turnover.csv")


def main() -> None:
    print("=== Step 1: 读取因子面板 ===")
    panel = preprocess(load_factor_panel())
    print(panel)
    print()

    print("=== Step 2: 计算 IC 与 IC均线 ===")
    ic_df = calc_ic(panel)
    print(ic_df)
    print()

    print("=== Step 3: 计算分层收益 ===")
    quantile_ret = calc_quantile_returns(panel, q=3)
    print(quantile_ret)
    print()

    print("=== Step 4: 计算多空价差曲线（Top-Bottom）===")
    spread = calc_top_bottom_spread(quantile_ret)
    print(spread)
    print()

    print("=== Step 5: 计算换手率 ===")
    turnover = calc_turnover(panel, top_n=2)
    print(turnover)
    print()

    print("=== Step 6: 导出结果 ===")
    export_results(ic_df, quantile_ret, spread, turnover)


if __name__ == "__main__":
    main()
