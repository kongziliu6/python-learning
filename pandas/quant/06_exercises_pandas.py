"""
Pandas 练习题（量化数据开发方向）

练习方式：
1) 先独立完成 TODO 部分
2) 再运行并检查输出是否符合预期
"""

import pandas as pd


def exercise_1() -> None:
    print("\n[练习 1] 计算每只股票日收益率")
    data = pd.DataFrame(
        {
            "date": ["2025-01-01", "2025-01-02", "2025-01-03", "2025-01-01", "2025-01-02"],
            "symbol": ["AAA", "AAA", "AAA", "BBB", "BBB"],
            "close": [10.0, 10.2, 10.5, 20.0, 20.8],
        }
    )
    data["date"] = pd.to_datetime(data["date"])
    data = data.sort_values(["symbol", "date"])

    # TODO: 使用 groupby + pct_change 计算 ret_1d 列
    data["ret_1d"] = data.groupby("symbol")["close"].pct_change()
    print(data)


def exercise_2() -> None:
    print("\n[练习 2] 缺失值处理")
    df = pd.DataFrame(
        {
            "date": ["2025-01-01", "2025-01-02", "2025-01-03"],
            "close": [10.0, None, 10.4],
            "volume": [1000, None, 1300],
        }
    )

    # TODO:
    # 1. close 用前向填充
    # 2. volume 缺失填 0
    df["close"] = df["close"].ffill()
    df["volume"] = df["volume"].fillna(0)
    print(df)


def exercise_3() -> None:
    print("\n[练习 3] 透视表与排序")
    df = pd.DataFrame(
        {
            "date": ["2025-01-01", "2025-01-01", "2025-01-02", "2025-01-02"],
            "symbol": ["AAA", "BBB", "AAA", "BBB"],
            "close": [10.0, 20.0, 10.3, 20.1],
        }
    )

    # TODO:
    # 1. 生成宽表（date 为 index，symbol 为 columns，close 为 values）
    # 2. 按 2025-01-02 当日涨幅排序（提示：先算 pct_change）
    wide = df.pivot(index="date", columns="symbol", values="close")
    returns = wide.pct_change().iloc[-1].sort_values(ascending=False)
    print("宽表:")
    print(wide)
    print("2025-01-02 当日涨幅排序:")
    print(returns)


if __name__ == "__main__":
    exercise_1()
    exercise_2()
    exercise_3()
