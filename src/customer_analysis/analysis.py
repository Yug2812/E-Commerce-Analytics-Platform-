def customer_revenue(df):
    return (
        df.groupby("customer_id")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .to_dict()
    )


def customer_order_frequency(df):
    return (
        df.groupby("customer_id")["order_id"]
        .nunique()
        .sort_values(ascending=False)
        .to_dict()
    )
