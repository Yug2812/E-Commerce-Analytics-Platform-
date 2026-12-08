def calculate_kpis(df):
    total_revenue = float(df["revenue"].sum())
    total_orders = int(df["order_id"].nunique())
    total_customers = int(df["customer_id"].nunique())

    repeat_customers = int(
        (df.groupby("customer_id")["order_id"].nunique() > 1).sum()
    )

    repeat_customer_rate = (
        repeat_customers / total_customers * 100
        if total_customers else 0
    )

    return {
        "total_revenue": total_revenue,
        "total_orders": total_orders,
        "total_customers": total_customers,
        "average_order_value": (
            total_revenue / total_orders if total_orders else 0
        ),
        "repeat_customers": repeat_customers,
        "repeat_customer_rate": round(repeat_customer_rate, 2)
    }
