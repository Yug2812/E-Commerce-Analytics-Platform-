def calculate_sales_metrics(df):
    total_revenue = float(df["revenue"].sum())
    total_orders = int(df["order_id"].nunique())
    total_customers = int(df["customer_id"].nunique())

    return {
        "total_revenue": total_revenue,
        "total_orders": total_orders,
        "total_customers": total_customers,
        "average_order_value": (
            total_revenue / total_orders if total_orders else 0
        )
    }


def revenue_by_category(df):
    result = (
        df.groupby("category")["revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    return result.to_dict()


def top_products(df, limit=10):
    result = (
        df.groupby("product")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(limit)
    )

    return result.to_dict()


def monthly_revenue(df):
    result = (
        df.assign(month=df["order_date"].dt.to_period("M").astype(str))
        .groupby("month")["revenue"]
        .sum()
        .sort_index()
    )

    return result.to_dict()
