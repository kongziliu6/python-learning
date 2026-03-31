import pandas as pd


def main() -> None:
    orders = pd.DataFrame(
        {
            "order_id": [1001, 1002, 1003, 1004, 1005],
            "customer_id": [1, 2, 1, 3, 2],
            "amount": [120, 200, 150, 300, 180],
        }
    )

    customers = pd.DataFrame(
        {
            "customer_id": [1, 2, 3],
            "customer_name": ["Alice", "Bob", "Charlie"],
            "city": ["Beijing", "Shanghai", "Shenzhen"],
        }
    )

    print("=== 1) 按客户分组统计 ===")
    grouped = (
        orders.groupby("customer_id")["amount"]
        .agg(["count", "sum", "mean"])
        .rename(columns={"count": "order_count", "sum": "total_amount", "mean": "avg_amount"})
    )
    print(grouped)
    print()

    print("=== 2) 订单与客户信息合并（merge）===")
    merged = pd.merge(orders, customers, on="customer_id", how="left")
    print(merged)
    print()

    print("=== 3) 按城市统计总消费 ===")
    city_summary = merged.groupby("city")["amount"].sum().reset_index(name="city_total_amount")
    print(city_summary)


if __name__ == "__main__":
    main()
