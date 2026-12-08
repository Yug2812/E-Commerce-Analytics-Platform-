from src.ingestion.loader import load_orders
from src.analytics.sales_analysis import calculate_sales_metrics
from src.kpi.calculations import calculate_kpis


def test_sales_metrics():
    df = load_orders("data/sample/orders.csv")
    metrics = calculate_sales_metrics(df)

    assert metrics["total_orders"] == 15
    assert metrics["total_customers"] == 9
    assert metrics["total_revenue"] > 0


def test_kpi_calculations():
    df = load_orders("data/sample/orders.csv")
    kpis = calculate_kpis(df)

    assert kpis["total_orders"] == 15
    assert kpis["total_customers"] == 9
    assert kpis["repeat_customers"] == 5
