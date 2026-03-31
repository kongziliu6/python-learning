import pandas as pd


def main() -> None:
    print("=== 1) 创建 Series ===")
    scores = pd.Series([88, 92, 79], index=["Alice", "Bob", "Charlie"], name="score")
    print(scores)
    print()

    print("=== 2) 访问 Series 元素 ===")
    print("Bob 的分数:", scores["Bob"])
    print("平均分:", scores.mean())
    print()

    print("=== 3) 创建 DataFrame ===")
    df = pd.DataFrame(
        {
            "name": ["Alice", "Bob", "Charlie", "David"],
            "age": [23, 25, 22, 24],
            "score": [88, 92, 79, 95],
        }
    )
    print(df)
    print()

    print("=== 4) 基础信息 ===")
    print("前两行:")
    print(df.head(2))
    print()
    print("列名:", df.columns.tolist())
    print("描述统计:")
    print(df.describe())


if __name__ == "__main__":
    main()
