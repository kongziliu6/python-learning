import pandas as pd


def main() -> None:
    df = pd.DataFrame(
        {
            "name": ["Alice", "Bob", "Charlie", "David", "Eva"],
            "city": ["Beijing", "Shanghai", "Beijing", "Guangzhou", "Shanghai"],
            "score": [88, 92, 79, 95, 85],
            "age": [23, 25, 22, 24, 26],
        }
    )

    print("=== 原始数据 ===")
    print(df)
    print()

    print("=== 1) 选择列 ===")
    print(df[["name", "score"]])
    print()

    print("=== 2) 条件筛选（score >= 90）===")
    high_score = df[df["score"] >= 90]
    print(high_score)
    print()

    print("=== 3) 多条件筛选（city 为 Shanghai 且 age > 24）===")
    complex_filter = df[(df["city"] == "Shanghai") & (df["age"] > 24)]
    print(complex_filter)
    print()

    print("=== 4) 排序（按 score 降序）===")
    sorted_df = df.sort_values(by="score", ascending=False)
    print(sorted_df)


if __name__ == "__main__":
    main()
