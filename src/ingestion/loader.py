from pathlib import Path
import pandas as pd


def load_orders(file_path):
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    df = pd.read_csv(path)

    required_columns = {
        "order_id",
        "customer_id",
        "product",
        "category",
        "quantity",
        "unit_price",
        "order_date"
    }

    missing = required_columns - set(df.columns)

    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    df["order_date"] = pd.to_datetime(
        df["order_date"], errors="raise"
    )

    df["revenue"] = df["quantity"] * df["unit_price"]

    return df
