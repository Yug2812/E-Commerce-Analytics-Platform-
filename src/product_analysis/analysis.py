def product_performance(df):
    result = (
        df.groupby("product")
        .agg(
            units_sold=("quantity", "sum"),
            total_revenue=("revenue", "sum")
        )
        .sort_values("total_revenue", ascending=False)
    )

    return result.reset_index().to_dict(orient="records")
