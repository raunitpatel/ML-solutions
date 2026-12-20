import pandas as pd


def orders_with_customers(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    """
    Inner join on orders.customer_id == customers.id. Columns: order_id,
    customer_id, name, amount. Sorted by order_id, fresh 0..n-1 index.
    """
    merged =  customers.merge(orders,left_on = "id", right_on = "customer_id", how = "inner")
    return merged[["order_id", "customer_id", "name", "amount"]].sort_values(
        "order_id", ignore_index=True
    )

def customer_totals(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    """
    One row per customer: id, name, n_orders (int), total (sum of amount).
    No orders -> n_orders 0, total 0.0. Sorted by id, fresh index.
    """
    totals = orders.groupby("customer_id")["amount"].agg(
        n_orders="size",
        total="sum",
    )

    df = customers.merge(totals, left_on="id", right_index=True, how="left")
    df["n_orders"] = df["n_orders"].fillna(0).astype(int)
    df["total"] = df["total"].fillna(0.0).astype(float)

    return df[["id", "name", "n_orders", "total"]].sort_values(
        "id", ignore_index=True
    )


def customers_without_orders(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    """Rows of customers whose id appears in no order, original order, fresh index."""
    mask = ~customers["id"].isin(orders["customer_id"])
    return customers.loc[mask].reset_index(drop=True)


def safe_merge(left: pd.DataFrame, right: pd.DataFrame, key: str) -> pd.DataFrame:
    """
    Left join on `key`, keeping left's row order, fresh index. Raises
    ValueError if `right` repeats a key value.
    """
    return left.merge(right, on=key, how="left", validate="m:1").reset_index(drop=True)
