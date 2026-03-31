import time

import pandas as pd


def build_data(n: int = 200_000) -> pd.DataFrame:
    # 构造可复现实验数据
    idx = pd.RangeIndex(n)
    df = pd.DataFrame(
        {
            "symbol": [f"S{i % 200:03d}" for i in idx],
            "close": (idx % 1000) / 10 + 10,
            "volume": (idx % 5000) + 100,
        }
    )
    return df


def benchmark_vectorized_vs_apply(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()

    print("=== 1) 向量化 vs apply(axis=1) ===")
    t0 = time.perf_counter()
    out["turnover_vec"] = out["close"] * out["volume"]
    t1 = time.perf_counter()

    t2 = time.perf_counter()
    out["turnover_apply"] = out.apply(lambda r: r["close"] * r["volume"], axis=1)
    t3 = time.perf_counter()

    vec_ms = (t1 - t0) * 1000
    apply_ms = (t3 - t2) * 1000
    print(f"向量化耗时: {vec_ms:.2f} ms")
    print(f"apply耗时 : {apply_ms:.2f} ms")
    print(f"apply/向量化 约 {apply_ms / max(vec_ms, 1e-9):.1f} 倍")
    print()
    return out


def memory_optimization(df: pd.DataFrame) -> pd.DataFrame:
    print("=== 2) 内存优化（category + downcast）===")
    before = df.memory_usage(deep=True).sum()

    opt = df.copy()
    opt["symbol"] = opt["symbol"].astype("category")
    opt["volume"] = pd.to_numeric(opt["volume"], downcast="integer")
    opt["close"] = pd.to_numeric(opt["close"], downcast="float")
    opt["turnover_vec"] = pd.to_numeric(opt["turnover_vec"], downcast="float")

    after = opt.memory_usage(deep=True).sum()
    print(f"优化前内存: {before / 1024 / 1024:.2f} MB")
    print(f"优化后内存: {after / 1024 / 1024:.2f} MB")
    print(f"内存下降占比: {(1 - after / before) * 100:.1f}%")
    print()
    return opt


def groupby_tips(df: pd.DataFrame) -> None:
    print("=== 3) groupby常用优化小建议（示例）===")
    t0 = time.perf_counter()
    # 只聚合需要的列，减少无关列参与计算
    g = df.groupby("symbol", observed=True)["turnover_vec"].mean()
    t1 = time.perf_counter()
    print(f"groupby均值耗时: {(t1 - t0) * 1000:.2f} ms")
    print("前5个分组结果:")
    print(g.head())
    print()


def main() -> None:
    print("构造测试数据...")
    df = build_data()
    print(df.head())
    print()

    perf_df = benchmark_vectorized_vs_apply(df)
    optimized_df = memory_optimization(perf_df)
    groupby_tips(optimized_df)

    print("=== 实战建议总结 ===")
    print("1) 能向量化就不要逐行apply")
    print("2) 字符串维度列优先尝试category")
    print("3) 数值列可downcast降低内存占用")
    print("4) groupby只选必要列、减少中间拷贝")


if __name__ == "__main__":
    main()
