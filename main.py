import json
from pathlib import Path

from src.ingestion.loader import load_orders
from src.analytics.sales_analysis import (
    calculate_sales_metrics,
    revenue_by_category,
    top_products,
    monthly_revenue
)
from src.kpi.calculations import calculate_kpis
from src.customer_analysis.analysis import (
    customer_revenue,
    customer_order_frequency
)
from src.product_analysis.analysis import product_performance


def main():
    dataset = "data/sample/orders.csv"

    df = load_orders(dataset)

    report = {
        "sales_metrics": calculate_sales_metrics(df),
        "business_kpis": calculate_kpis(df),
        "revenue_by_category": revenue_by_category(df),
        "top_products": top_products(df),
        "monthly_revenue": monthly_revenue(df),
        "customer_revenue": customer_revenue(df),
        "customer_order_frequency": customer_order_frequency(df),
        "product_performance": product_performance(df)
    }

    Path("reports").mkdir(exist_ok=True)

    with open(
        "reports/analytics_report.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(report, file, indent=4, default=str)

    print("E-Commerce Analytics completed.")
    print(f"Total Revenue: ₹{report['sales_metrics']['total_revenue']:,.2f}")
    print(f"Total Orders: {report['sales_metrics']['total_orders']}")
    print(f"Total Customers: {report['sales_metrics']['total_customers']}")
    print(
        f"Average Order Value: "
        f"₹{report['sales_metrics']['average_order_value']:,.2f}"
    )
    print("Report generated: reports/analytics_report.json")


if __name__ == "__main__":
    main()
